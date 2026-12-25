"""Tạo DÂN LÀNG QUÊ: 3 người và 4 con vật miền quê Việt Nam, mỗi nhân vật có bộ xương và 3 động tác.

Cách chạy: kéo file này thả vào  chay-script.bat.
Muốn dựng riêng vài nhân vật thì điền tên vào CHON bên dưới, ví dụ  CHON = ["trau", "vit"].
Chú ý: script ghi đè các file cùng tên trong  file-blender/  và  mo-hinh/  (nhan-vat/lang-que, dong-vat/lang-que).

Hình thân người lấy từ lang-mua-hoi/nhan_vat.py, hình thú lấy từ con_vat.py; ở đây chỉ ghép, gắn xương và diễn hoạt.
Hình viết theo trục của thu_vien (x ngang, y lên, z ra trước mặt); xương và động tác theo trục Blender (mặt hướng -Y).
"""
import copy
import json
import math
import os
import struct
import sys
from contextlib import contextmanager
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent / "lang-mua-hoi"))
import bpy
import kho
from bo_dung_hinh import HAI_BEN, Matrix, NhanVat, Vector, cong, cos, ma_mau, muot, np, pi, sin, tau
import thu_vien as tv
import con_vat as cv
import chat as bang_chat

CHON = []  # để trống là dựng tất cả

# ===== BẢNG MÀU: đổi ở đây để ra bộ đồ khác =====
MAU_BAC = {"da": "#b07a54", "ao": "#6a4a36", "quan": "#3a3835", "toc": "#8d8781", "phu": "#5a3e2d"}
MAU_CO = {"da": "#dcab88", "ao": "#9a4a60", "quan": "#23212a", "toc": "#1d1719", "phu": "#8f4058"}
MAU_BE = {"da": "#b98660", "ao": "#8a6242", "quan": "#46566b", "toc": "#1c1614", "phu": "#6d4a30"}
MAU_NON = {"la1": "#dccb98", "la2": "#cbb780", "vien": "#94713c", "chi": "#a48a55", "quai": "#8f3a4c"}

# ===== CẦU NỐI: hình của thu_vien (Khoi) sang nhân vật có xương =====
MANH = {}  # các mảnh người đã dựng, theo tên
NHUOM = ("vai", "long", "da", "vay", "la-xanh")
for _q in NHUOM:  # "<x>-nhuom": chỉ lấy vân nổi và độ nhám của ảnh <x>, màu đúng bằng màu đỉnh
    bang_chat.CO_TRON.setdefault(f"{_q}-nhuom", (.85, 0))


def _giu(k, **_):
    MANH[k.ten] = k


tv.Khoi.xong = _giu  # nhan_vat.py gọi xong() thì giữ mảnh lại, không ghi file nào
tv.xuat = lambda *a, **k: None
Khoi = tv.Khoi


def len_xuong(a, b, x):
    """0 khi x <= a, 1 khi x >= b, chuyển mềm; dùng cho cả mảng. a > b thì ngược lại."""
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def chuoi(cac):
    """Trọng số nối tiếp: [(xương, None), (xương, f), ...]; f(V) là phần nhường cho xương đó và các xương sau."""
    def f(V):
        w, con = {}, np.ones(len(V))
        for ten, g in reversed(cac):
            q = np.ones(len(V)) if g is None else np.asarray(g(V), float)
            w[ten] = w.get(ten, 0) + con * q
            con = con * (1 - q)
        return w
    return f


class NhanVatThat(NhanVat):
    """Nhân vật bán tả thực: lưới có UV, chất liệu trỏ tới ảnh dùng chung trong chat-lieu/."""

    def nhap(self, k, o={}, doi_xuong=None, doi_chat={}, sua=None, bo=(), giu=1.0):
        """Đưa một Khoi vào nhân vật. o: màu từng ô. doi_xuong: {tên xương cũ: tên mới}. sua(V, w, i): chỉnh từng lưới con. bo: chất liệu bỏ đi. giu: tỉ lệ tam giác giữ lại."""
        V, W = [], {}
        for i, (P, (bat, dai, w)) in enumerate(zip(k.V, k.W)):
            P = P if sua is None else sua(P.copy(), w, i)
            V.append(P)
            for b, g in w.items():
                b = (doi_xuong or {}).get(b, b)
                for b2, g2 in (b(P) if callable(b) else {b: np.ones(dai)}).items():
                    W.setdefault(b2, np.zeros(k.n))[bat:bat + dai] += g * g2
        V, C = np.concatenate(V), np.concatenate(k.C)
        xa = np.zeros(len(k.F), bool)
        for _, _, f0, so_f, _, noi in k.D:
            xa[f0:f0 + so_f] = noi == "xa"
        chon = [i for i in range(len(k.F)) if not xa[i] and k.H[i] not in bo]
        dung = np.zeros(len(V), bool)
        dung[[j for i in chon for j in k.F[i]]] = True
        so = np.cumsum(dung) - 1
        P = V[dung]
        me = bpy.data.meshes.new(k.ten)
        me.from_pydata(np.stack([P[:, 0], -P[:, 2], P[:, 1]], 1).tolist(), [], [[int(so[j]) for j in k.F[i]] for i in chon])
        H = [doi_chat.get(k.H[i], k.H[i]) for i in chon]
        ds = sorted(set(H))
        for h in ds:
            me.materials.append(tv.vat_lieu(f"goc.{h}"))
        me.polygons.foreach_set("material_index", [ds.index(h) for h in H])
        g = np.concatenate([k.F[i] for i in chon])
        so_goc = [len(k.F[i]) for i in chon]
        nhan = np.repeat([ma_mau(o.get(k.O[i], "#ffffff")) / bang_chat.trung_binh(h) for i, h in zip(chon, H)], so_goc, 0)
        a = me.color_attributes.new("Mau", "FLOAT_COLOR", "CORNER")
        a.data.foreach_set("color", np.c_[np.clip(C[g] * nhan, 0, 1), np.ones(len(g))].astype("f4").ravel())
        me.uv_layers.new(name="UV").data.foreach_set("uv", np.concatenate([k.U[i] for i in chon]).astype("f4").ravel())
        ob = bpy.data.objects.new(k.ten, me)
        self.canh.collection.objects.link(ob)
        tong = sum(W.values())
        for b, w in W.items():
            q = ob.vertex_groups.new(name=b)
            for i in np.nonzero((w > .01) & dung)[0]:
                q.add([int(so[i])], float(w[i] / tong[i]), "REPLACE")
        if giu < 1:
            md = ob.modifiers.new("Giam luoi", "DECIMATE")
            md.ratio = giu
            bpy.context.view_layer.objects.active = ob
            bpy.ops.object.modifier_apply(modifier=md.name)
        self.phan.append(ob)
        return self

    def luu(self):
        """Lưu như cũ, rồi ghi lại .glb: vật liệu chỉ trỏ tới ảnh dùng chung nên file nhẹ."""
        for im in bpy.data.images:
            if "chat-lieu" in im.filepath:
                im.filepath = "//../../../chat-lieu/" + im.filepath.replace("\\", "/").rsplit("/", 1)[-1]
        goc = bpy.ops.export_scene.gltf
        super().luu()
        cho = kho.duong(*self.file.split("/"))
        f = kho.MO_HINH / f"{cho}.glb"
        tam = f.with_name("_xuong.glb")
        goc(filepath=str(tam), export_format="GLB", use_selection=True, export_animations=True, export_animation_mode="ACTIONS",
            export_image_format="NONE", export_vertex_color="ACTIVE", export_all_vertex_colors=False)
        J, B = kho.doc_glb(tam.read_bytes())
        tam.unlink()
        gan_chat(J, "../" * len(cho.split("/")))
        h = json.dumps(J, ensure_ascii=False, separators=(",", ":")).encode()
        h += b" " * (-len(h) % 4)
        B = bytes(B) + b"\0" * (-len(B) % 4)
        d = struct.pack("<4sII", b"glTF", 2, 28 + len(h) + len(B)) + struct.pack("<I4s", len(h), b"JSON") + h + struct.pack("<I4s", len(B), b"BIN\0") + B
        kho.ghi_file(f, d)
        print("  nhẹ:", len(d) // 1024, "KB |", len(J["materials"]), "vật liệu |", len(J.get("animations", [])), "động tác")


def gan_chat(J, cap):
    """Thay phần vật liệu của .glb có xương: trỏ tới ảnh trong chat-lieu/ như các mẫu khác."""
    anh = {}
    J["samplers"], J["images"], J["textures"] = [{"magFilter": 9729, "minFilter": 9987, "wrapS": 10497, "wrapT": 10497}], [], []

    def tro(a):
        if a not in anh:
            anh[a] = len(J["images"])
            J["images"].append({"uri": cap + "chat-lieu/" + a})
            J["textures"].append({"source": anh[a], "sampler": 0})
        return {"index": anh[a]}
    for m in J["materials"]:
        ten = m["name"]
        ch = ten.partition(".")[2]
        goc, bang = ch.removesuffix("-nhuom"), bang_chat.CO_ANH
        r = {"baseColorFactor": [1, 1, 1, 1]}
        r["roughnessFactor"], r["metallicFactor"] = bang[goc][2:4] if goc in bang else bang_chat.CO_TRON.get(ch, (.75, 0))
        m.clear()
        m.update({"name": ten, "doubleSided": True, "pbrMetallicRoughness": r})
        if goc in bang:
            if goc == ch:
                r["baseColorTexture"] = tro(f"{goc}-mau.jpg")
            r["metallicRoughnessTexture"] = tro(f"{goc}-nham.jpg")
            m["normalTexture"] = tro(f"{goc}-noi.jpg") | {"scale": bang[goc][4]}
    if not anh:
        del J["samplers"], J["images"], J["textures"]


# ===================================================================
#                               NGƯỜI
# ===================================================================
# Khớp của người cao 1,72 (chưa nhân ti_le), trục Blender. LONG_TAY là chỗ nắm trong lòng bàn tay.
VAI, KHUYU, LONG_TAY = (.207, 0, 1.285), (.2185, 0, 1.045), (.200, 0, .707)
HANG, GOI, CO_CHAN = (.10, 0, .82), (.10, 0, .45), (.10, 0, .10)
CO_DAU = 1.455  # đầu thu nhỏ quanh cao độ cằm này
HINH_DAU = np.ones(3)  # trẻ con: mặt ngắn và tròn hơn
CAO_MAT = [1.622]      # trẻ con: mắt nằm thấp hơn, trán cao
BE = [1.0]      # bề ngang của người đang dựng
NAM = set()     # bên tay đang nắm (0 phải, 1 trái)


def ben(s, d):
    return (s * d[0] * BE[0], d[1], d[2])


def nap_nguoi():
    """Nạp hình người một lần. Bàn tay thay bằng bàn tay nắm ở bên nào cầm đồ."""
    if "nhan_vat" not in sys.modules:
        import nhan_vat
        nhan_vat._ban_tay = nhan_vat.ban_tay
        nhan_vat.ban_tay = lambda k, i, s: (nam_tay if i in NAM else nhan_vat._ban_tay)(k, i, s)
    return sys.modules["nhan_vat"]


def nam_tay(k, i, s):
    """Bàn tay nắm hờ quanh một cán nằm theo trục trước sau tại LONG_TAY."""
    nn = nap_nguoi()
    x, cx, cy = s * nn.VAI, s * .200, .707
    with nn.da(k):
        nn.ong_vai(k, [(.716, .0110, .036, .035, -s * .001, .002), (.735, .0145, .0385, .036, 0, .002), (.760, .0155, .0375, .035, 0, .002), (.785, .0150, .031, .030, 0, .001), (.812, .0165, .0245, .0245, 0, 0)], 12, 7, dau=True, tam=(x, 0))
        for j, (z, r) in enumerate(((.0275, .0088), (.0095, .0092), (-.0085, .0088), (-.0255, .0078))):
            g = np.radians([20, -30, -80, -135, -190, -225])
            R = np.array([.027, .0275, .0265, .025, .0235, .021])
            P = [(cx + s * math.cos(a) * q, cy + math.sin(a) * q, z) for a, q in zip(g, R)]
            k.ong("#fff6f2", P, np.array([1.05, 1.1, 1.0, .95, .85, .35]) * r, 6, c2="#ffdccf")
        P = [(x - s * .002, .778, .022), (x - s * .010, .752, .042), (x - s * .024, .735, .046), (cx - s * .012, .7335, .034), (cx - s * .022, .727, .024)]
        k.ong("#fff6f2", P, [.0125, .0125, .0105, .0095, .0040], 6, c2="#ffdccf")


def mat_tre(V):
    """Mặt trẻ chừng 9 tuổi: trán cao, má bầu, sống mũi thấp và ngắn, miệng nhỏ, hàm ngắn, cằm lùi."""
    x, y, tr = np.abs(V[:, 0]), V[:, 1].copy(), np.clip((V[:, 2] - .02) / .05, 0, 1)
    g = lambda x0, y0, sx, sy: tr * np.exp(-((x - x0) / sx) ** 2 - ((y - y0) / sy) ** 2)
    V[:, 2] += -.0125 * g(0, 1.588, .015, .032) - .003 * g(0, 1.563, .022, .012) - .006 * g(0, 1.482, .032, .020) + .006 * g(.050, 1.548, .026, .028) + .005 * g(0, 1.71, .06, .04) - .004 * g(.050, 1.655, .03, .012)
    V[:, 0] *= 1 + .13 * np.exp(-((y - 1.548) / .040) ** 2) - .20 * g(0, 1.529, .040, .013) - .10 * g(.016, 1.566, .014, .012) + .03 * np.exp(-((y - 1.72) / .05) ** 2)
    V[:, 1] = np.interp(y, [1.30, CO_DAU, 1.622, 1.80], [1.30, CO_DAU, CAO_MAT[0], 1.80])


def toc_ba_chom():
    """Đầu cạo còn chân tóc, chừa chỏm trước trán và hai trái đào trên tai."""
    nn = nap_nguoi()
    k = nn.Khoi("toc-ba-chom")
    with k.theo("dau"):
        with nn.toc(k):
            for h in range(2):
                for i in range(9 - 2 * h):  # chỏm trước: từ thóp toả xuống trán
                    u = (i - 4 + h) / 4
                    P = nn.cong_([(u * .016, 1.775, .030 - .012 * abs(u)), (u * .036, 1.768, .066), (u * .050, 1.735, .096), (u * .050 + .003 * (i % 2), 1.700 + .006 * (i % 3) + .010 * abs(u), .106)], 7)
                    nn.lon(k, nn.ep(P, np.array([.004, .011, .014, .013, .011, .009, .006]) + .005 * h), .0115)
            for s in (1, -1):
                for i in range(8):  # trái đào: túm tóc tròn trên tai, ngọn chụm xuống
                    a = (i - 3.5) / 3.5
                    P = nn.cong_([(s * .088, 1.722, -.012 + a * .012), (s * .104, 1.700, -.012 + a * .034), (s * .106, 1.668, -.012 + a * .034), (s * .104, 1.640 + .005 * (i % 2), -.012 + a * .020)], 6)
                    nn.lon(k, nn.ep(P, [.004, .013, .017, .016, .012, .007]), .0115)
    nn.xong(k)
    # chân tóc lún phún: nhuộm mờ dần ngay trên da đầu
    d = MANH["dau-be"] = copy.deepcopy(MANH["dau"])
    d.ten = "dau"
    V = (d.V[0] - nn.MOC_MAT) / nn.PHONG_DAU + nn.MOC_MAT
    goc = np.abs(np.degrees(np.arctan2(V[:, 0], V[:, 2] + .012)))
    w = .75 * len_xuong(-.004, .016, V[:, 1] - np.interp(goc, *nn.CHAN_TOC))[:, None]
    d.C[0] = d.C[0] * (1 - w + w * np.array((.42, .40, .42)))


def mat_be():
    """Mắt trẻ con: lông mày ngắn, thưa, không nhíu; tròng mắt nhám để nắng khỏi loá trắng."""
    nap_nguoi().mat("mat-be", .55)
    k = MANH["mat-be"]
    for V, C, (_, dai, f0, so_f, _, _) in zip(k.V, k.C, k.D):
        if dai == 24:
            s = np.sign(V[:, 0].mean())
            V[:, 1] += .0045 * len_xuong(.050, .016, np.abs(V[:, 0])) - .003
            V[:, 0] = s * .0445 + (V[:, 0] - s * .0445) * .74
            C[:] = C * .6 + .06
        elif k.H[f0] == "nhua":
            k.H[f0:f0 + so_f] = ["vai-nhuom" if dai == 15 else "da-nguoi"] * so_f


def manh_nguoi(nv, M, ten, dau=.80, dat_chan=False, bo=(), giu={}, mat=1.0):
    """Ghép các mảnh nhan_vat vào nhân vật. dau: cỡ đầu so với mảnh gốc. dat_chan: chân trần, hạ bàn chân xuống đất. giu: {mảnh: tỉ lệ tam giác giữ lại}. mat: phóng mắt (trẻ con mắt to hơn)."""
    doi = {"lung": "nguc", "mat": lambda V: {"mat_T": (V[:, 0] > 0) * 1.0, "mat_P": (V[:, 0] <= 0) * 1.0}, "toc": "dau"}
    for i, n in ((0, "P"), (1, "T")):
        doi |= {f"vai_{i}": f"bap_tay_{n}", f"khuyu_{i}": f"cang_tay_{n}", f"tay_{i}": f"cang_tay_{n}", f"dui_{i}": f"dui_{n}", f"goi_{i}": f"cang_chan_{n}", f"chan_{i}": f"ban_chan_{n}"}
    if "toc_1" in nv.xuong:
        doi["toc"] = chuoi([("toc_1", None), ("toc_2", lambda V: len_xuong(1.24, 1.06, V[:, 1]))])
    for t in ten:
        k = MANH[t]
        la_dau = t in ("dau", "dau-be", "rau", "non", "phu-quai-non") or t.startswith(("mat-", "toc-"))

        def sua(V, w, i):
            if la_dau and i not in getattr(k, "than_minh", ()):
                if t.startswith("mat-") and mat != 1:
                    g = np.array([.0435, 1.622])
                    s = np.sign(V[:, :1].mean() or 1)
                    V[:, :2] = (V[:, :2] - g * (s, 1)) * mat + g * (s, 1)
                    V[:, 2] += .0012
                if mat != 1:
                    mat_tre(V)
                V[:] = (V - (0, CO_DAU, 0)) * HINH_DAU * dau + (0, CO_DAU, 0)
                return V
            if dat_chan and any(b.startswith("chan_") for b in w) and len(w) == 1:
                V[:, 1] -= .029
            co = len_xuong(1.37, 1.45, V[:, 1])[:, None]  # cổ thon theo cỡ đầu
            V[:, [0, 2]] *= 1 - co * (1 - dau) * .55
            V[:, 0] *= BE[0]
            return V
        nv.nhap(k, M, doi, {"phang": "da-nguoi", "vai": "vai-nhuom", "cao-su": "vai-nhuom", "nhua": "nhua"}, sua, bo, giu.get(t, 1))


def xuong_nguoi(dau=.80):
    y = lambda v: CO_DAU + (v - CO_DAU) * dau * HINH_DAU[1]
    x = {
        "goc": ((0, 0, 0), (0, 0, .15), None),
        "hong": ((0, 0, .88), (0, 0, 1.0), "goc"),
        "nguc": ((0, 0, 1.0), (0, 0, 1.36), "hong"),
        "dau": ((0, .01, 1.42), (0, .01, y(1.786)), "nguc"),
    }
    for s, n in HAI_BEN:
        x[f"bap_tay_{n}"] = (ben(s, VAI), ben(s, KHUYU), "nguc")
        x[f"cang_tay_{n}"] = (ben(s, KHUYU), ben(s, LONG_TAY), f"bap_tay_{n}")
        x[f"dui_{n}"] = (ben(s, HANG), ben(s, GOI), "hong")
        x[f"cang_chan_{n}"] = (ben(s, GOI), ben(s, CO_CHAN), f"dui_{n}")
        x[f"ban_chan_{n}"] = (ben(s, CO_CHAN), (s * .10 * BE[0], -.13, .03), f"cang_chan_{n}")
        x[f"mat_{n}"] = ((s * .0435 * dau, -.090 * dau, y(CAO_MAT[0])), (s * .0435 * dau, -.090 * dau, y(CAO_MAT[0] + .038)), "dau")
    return x


def non_la(M, y=1.735, r=.285, cao=.215, ngua=-.13):
    """Nón lá: từng nan lá xoè từ chóp, vành tre chằm nổi, cạp nón quấn chỉ, lòng nón thấy vành."""
    k = Khoi("non")
    m, vanh = 36, 11
    with k.theo("dau"), k.chat("vai-nhuom", co=.3), k.tai(0, y, -.012, rx=ngua):
        V, C = [], []
        for i in range(vanh * 2 + 1):
            t = i / (vanh * 2)
            for j in range(m):
                a = tau * (j + .15 * (j % 2)) / m
                rr = max(.0025, r * t) * (1 + (.004 if j % 2 else -.004))
                noi = .0022 if i % 2 else 0
                V.append((rr * sin(a), cao * (1 - t) ** .97 + noi - .003 * t * t * (j % 2), rr * cos(a)))
                c = ma_mau(MAU_NON["la1"] if (j // 2) % 2 else MAU_NON["la2"]) * (.90 if j % 2 else 1.03) * (.86 if i % 2 == 0 else 1.02)
                C.append(c * (1 + .05 * sin(j * 5.3) + .03 * sin(i * 1.7 + j)))
        F = [[i * m + j, (i + 1) * m + j, (i + 1) * m + (j + 1) % m, i * m + (j + 1) % m] for i in range(vanh * 2) for j in range(m)] + [list(range(m))]
        k.them(V, F, np.array(C), uv=np.array(V)[:, [0, 2]])
        n, V, C = 18, [], []  # mặt trong: thấy các vành tre
        for i in range(6):
            t = i / 5
            for j in range(n):
                a = tau * j / n
                V.append((max(.002, r * .985 * t) * sin(a), (cao - .012) * (1 - t) - .001, max(.002, r * .985 * t) * cos(a)))
                C.append(ma_mau(MAU_NON["la2"]) * (.75 if i % 2 else .55))
        k.them(V, [[i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j] for i in range(5) for j in range(n)], np.array(C))
        k.vanh(MAU_NON["vien"], 0, 0, 0, r, .0045, canh=36, ngang=4)
        k.vanh(MAU_NON["chi"], 0, .006, 0, r * .972, .0028, canh=36, ngang=3)
        k.cau(MAU_NON["vien"], 0, cao, 0, .006, .008, .006, 1)
    MANH["non"] = k


# ----- Động tác chung của người -----
def tho(p, t, tay=(1, 1)):
    h = sin(tau * t)
    p.gian("nguc", 1 + .010 * h, 1 + .006 * h)
    p.xoay("dau", .02 * sin(tau * t - .7), .02 * h, .04 * h)
    chop_mat(p, t)
    for (s, n), co_ in zip(HAI_BEN, tay):
        if co_:
            p.xoay(f"bap_tay_{n}", -.03, s * (-.05 + .012 * h))
            p.xoay(f"cang_tay_{n}", -.20 - .02 * h, s * .03)


def chop_mat(p, t, luc=(.62,)):
    dong = max(max(0, 1 - abs(t - x) / .035) for x in luc)
    for _, n in HAI_BEN:
        p.gian(f"mat_{n}", 1, 1 - .92 * dong)


def buoc_di(p, t, sai=.19, tay=(1, 1), nhun=.014):
    p.doi("goc", z=-.030 + nhun * cos(2 * tau * t + .6))
    p.xoay("hong", .03, .025 * sin(tau * t), .08 * cos(tau * t))
    p.xoay("nguc", .02, -.03 * sin(tau * t), -.15 * cos(tau * t))
    p.xoay("dau", -.03 + .015 * sin(2 * tau * t), 0, .06 * cos(tau * t))
    for (s, n), le, co_ in zip(HAI_BEN, (0, .5), tay):
        f = (t + le) % 1
        if f < .5:  # chân trụ, trượt về sau
            y, z, g = -sai + 4 * sai * f, 0, -.28 * (1 - muot(0, .10, f)) + .50 * muot(.36, .5, f)
        else:       # chân bước tới
            k = (f - .5) * 2
            y, z, g = sai - 2 * sai * muot(0, 1, k), .085 * sin(pi * k), .50 * (1 - muot(0, .45, k)) - .28 * muot(.55, 1, k)
        c = ben(s, CO_CHAN)
        p.voi(f"dui_{n}", f"cang_chan_{n}", (c[0] * .92, c[1] + y, c[2] + z + .12 * max(0, g)), (0, -1, 0))
        p.huong(f"ban_chan_{n}", g)
        if co_:
            p.xoay(f"bap_tay_{n}", .42 * cos(tau * (t + le)), s * -.05)
            p.xoay(f"cang_tay_{n}", -.32 - .14 * cos(tau * (t + le)), s * .03)


def xoay_co_tay(p, n, tu, den, hai_chieu=True, muc=1.0, toi_da=1.35):
    """Lật cẳng tay quanh trục của nó để hướng `tu` (lúc nghỉ) quay về `den`: bàn tay nắm đúng chiều cán."""
    b = f"cang_tay_{n}"
    m = p.bien(b).to_3x3()
    a = (m @ (Vector(p.nv.xuong[b][1]) - Vector(p.nv.xuong[b][0]))).normalized()
    u, v = m @ Vector(tu), Vector(den)
    u, v = u - a * u.dot(a), v - a * v.dot(a)
    if u.length < 1e-3 or v.length < 1e-3:
        return
    if hai_chieu and u.dot(v) < 0:
        v = -v
    g = math.atan2(a.dot(u.cross(v)), u.dot(v)) * muc
    g = max(-toi_da, min(toi_da, g))
    cha = p.bien(p.nv.xuong[b][2]).to_quaternion().to_matrix()
    p.q[b] = cha.inverted() @ Matrix.Rotation(g, 3, a) @ cha @ p.q[b]


CAN = (0, -1, 0)  # chiều cán trong bàn tay lúc nghỉ


def nam_que(diem, doc, phu, goc=(0, 0, 0), doc0=(0, 0, 1), phu0=(0, 1, 0)):
    """Phép biến đổi đưa một vật cầm tay (gốc, trục dọc, trục phụ lúc nghỉ) tới chỗ mới."""
    def khung(a, b):
        a = Vector(a).normalized()
        b = Vector(b)
        b = (b - a * b.dot(a)).normalized()
        return Matrix((a, b, a.cross(b))).transposed()
    R = khung(doc, phu) @ khung(doc0, phu0).inverted()
    return Matrix.Translation(diem) @ R.to_4x4() @ Matrix.Translation(-Vector(goc))


# ----- Bác nông dân -----
def bac_nong_dan():
    M, D = MAU_BAC, .80
    nn = nap_nguoi()
    BE[0] = 1.0
    HINH_DAU[:], CAO_MAT[0] = 1, 1.622
    NAM.clear(), NAM.add(0), NAM.add(1)
    nn.tay("tay-bac", [(1.2, .055), (1.12, .057), (1.05, .060), (.985, .064)], da_tu=1.02)
    nn.quan("quan-bac", [(.31, .080), (.38, .083), (.45, .082), (.52, .082), (.65, .088), (.80, .095)])
    non_la(M)
    nv = NhanVatThat("Bac nong dan", "dan-lang-que/bac-nong-dan", .985)
    nv.xuong = {**xuong_nguoi(D), "cuoc": ((-.5, 0, 0), (-.5, 0, .4), "goc")}
    manh_nguoi(nv, M, ["dau", "mat-gia", "toc-nam", "rau", "non", "phu-khan-ran", "ao-ba-ba", "tay-bac", "quan-bac"], D, True, ("cao-su",), {"rau": .5, "toc-nam": .55, "phu-khan-ran": 1, "ao-ba-ba": .75, "dau": .8, "tay-bac": .9})
    # Cuốc: lúc nghỉ đứng thẳng, lưỡi ở dưới quay ra trước
    k = Khoi("cuoc")
    with k.theo("cuoc"):
        with k.chat("go-tron", co=.5, huong="y"):
            k.ong("#a97c4c", [(-.5 + .003 * sin(y * 7), y, .002 * sin(y * 11)) for y in np.linspace(.0, 1.30, 12)], [.017, .0175, .0165, .016, .0155, .0155, .015, .015, .0155, .016, .0165, .013], 10)
            k.ong("#8a6238", [(-.5, .012, -.012), (-.5, .040, .040)], [.017, .012], 8)
        with k.chat("thep"):
            k.ong("#5a5048", [(-.5, .035, -.022), (-.5, .035, .026)], [.027, .027], 12)
            V, C = [], []
            for z, y, w, d in ((.020, .046, .036, .007), (.050, .046, .060, .006), (.095, .040, .074, .005), (.160, .026, .079, .004), (.215, .008, .082, .0012)):
                for u in (-1, -.5, 0, .5, 1):
                    for q in (1, -1):
                        V.append((-.5 + u * w, y + q * d - .006 * u * u, z))
                        C.append(ma_mau("#6a5a4c" if z < .15 else "#b9b5ae") * (.8 if q < 0 else 1))
            I = lambda i, j, q: i * 10 + j * 2 + q
            F = [[I(i, j, 0), I(i + 1, j, 0), I(i + 1, j + 1, 0), I(i, j + 1, 0)] for i in range(4) for j in range(4)] + [[I(i, j, 1), I(i, j + 1, 1), I(i + 1, j + 1, 1), I(i + 1, j, 1)] for i in range(4) for j in range(4)]
            F += [[I(i, 0, 0), I(i, 0, 1), I(i + 1, 0, 1), I(i + 1, 0, 0)] for i in range(4)] + [[I(i, 4, 1), I(i, 4, 0), I(i + 1, 4, 0), I(i + 1, 4, 1)] for i in range(4)]
            F += [[I(4, j, 0), I(4, j, 1), I(4, j + 1, 1), I(4, j + 1, 0)] for j in range(4)] + [[I(0, j, 1), I(0, j, 0), I(0, j + 1, 0), I(0, j + 1, 1)] for j in range(4)]
            k.them(V, F, np.array(C))
    nv.nhap(k)
    nv.dung_xuong()
    goc = (-.5, 0, 0)

    def nam(p, n, m, z, khuyu):
        """Tay n nắm cán cuốc ở độ cao z của cán."""
        p.voi(f"bap_tay_{n}", f"cang_tay_{n}", m @ Vector((-.5, 0, z)), khuyu)
        xoay_co_tay(p, n, CAN, m.to_3x3() @ Vector((0, 0, 1)))

    def vac(p):
        """Cuốc gác vai phải, lưỡi ở sau lưng."""
        tua, doc = Vector((-.165, .02, 1.372)), Vector((-.10, -.86, -.42)).normalized()
        m = p.bien("nguc") @ nam_que(tua - doc * .66, doc, (0, -.2, -1), goc)
        p.dat("cuoc", m)
        nam(p, "P", m, 1.02, (-.7, .3, -1))

    def dung(p, t):
        tho(p, t, (1, 0))
        vac(p)

    def di(p, t):
        buoc_di(p, t, tay=(1, 0))
        vac(p)

    def cuoc(p, t):
        # nhấc cuốc lên cao, bổ xuống, kéo đất về
        len_ = muot(.05, .42, t) - muot(.46, .60, t)
        cham = muot(.52, .60, t) - muot(.78, 1, t)
        keo = muot(.62, .80, t) - muot(.84, 1, t)
        p.doi("goc", y=.03 * cham, z=-.075 - .05 * cham)
        p.xoay("hong", .22 + .22 * cham - .18 * len_)
        p.xoay("nguc", .16 + .18 * cham - .22 * len_, 0, -.08)
        p.xoay("dau", -.10 - .10 * cham + .04 * len_)
        for s, n in HAI_BEN:
            c = ben(s, CO_CHAN)
            p.voi(f"dui_{n}", f"cang_chan_{n}", (c[0] * 1.5, c[1] + (-.17 if s > 0 else .14), c[2]), (s * .25, -1, 0))
            p.huong(f"ban_chan_{n}", 0, 0, s * .2)
        thap, cao = Vector((-.01, -1.06 + .12 * keo, .03)), Vector((-.03, -.62, 2.02))
        E = thap.lerp(cao, len_)
        E.y -= .26 * sin(pi * len_)
        E.z += .16 * (1 - cham) * (1 - len_)
        tay_ = Vector((-.02, -.52, .84)).lerp(Vector((-.02, -.40, 1.36)), len_)
        m = nam_que(E, (tay_ - E).normalized(), (0, .55, -1), goc)
        p.dat("cuoc", m)
        k = (tay_ - E).length
        nam(p, "P", m, k - .13, (-1, .3, -.6))
        nam(p, "T", m, k + .13, (1, .3, -.6))
        chop_mat(p, t, (.56,))

    nv.ghi("Dung tho", dung, 72, 2)
    nv.ghi("Di bo", di, 28)
    nv.ghi("Cuoc dat", cuoc, 48)
    nv.luu()


# ----- Cô gái gánh hàng -----
def co_gai_ganh_hang():
    M, D = MAU_CO, .80
    nn = nap_nguoi()
    BE[0] = .93
    HINH_DAU[:], CAO_MAT[0] = 1, 1.622
    NAM.clear(), NAM.add(0)
    nn.tay("tay-co", [(1.2, .052), (1.12, .049), (1.045, .046), (.985, .048), (.91, .047), (.845, .049)])
    non_la(M, 1.745)
    nv = NhanVatThat("Co gai ganh hang", "dan-lang-que/co-gai-ganh-hang", .945)
    # Quang gánh: đòn tre trên vai phải, hai thúng treo bốn dây
    huong = np.array((-.16, -.987, 0))
    giua = np.array((-.150, .0, 1.366))
    dau_don = {k: giua + huong * k * .74 + (0, 0, -.045) for k in (1, -1)}
    x = xuong_nguoi(D)
    x["toc_1"] = ((0, .10, 1.36), (0, .13, 1.16), "dau")
    x["toc_2"] = ((0, .13, 1.16), (0, .13, .95), "toc_1")
    x["don"] = (tuple(giua), tuple(giua + (0, 0, .15)), "goc")
    x["thung_truoc"] = (tuple(dau_don[1]), tuple(dau_don[1] - (0, 0, .5)), "don")
    x["thung_sau"] = (tuple(dau_don[-1]), tuple(dau_don[-1] - (0, 0, .5)), "don")
    nv.xuong = x
    manh_nguoi(nv, M, ["dau", "mat-nu", "toc-dai", "non", "phu-quai-non", "ao-ba-ba", "tay-co", "quan-rong"], D, giu={"toc-dai": .3, "non": .85, "ao-ba-ba": .6, "dau": .7, "mat-nu": .7, "tay-co": .6, "quan-rong": .55, "phu-quai-non": .6})
    k = Khoi("quang-ganh")
    g3 = lambda q: (q[0], q[2], -q[1])  # điểm Blender sang trục của Khoi
    dong = lambda q: cong([dau_don[-1], giua + huong * -.37 + (0, 0, -.008), giua, giua + huong * .37 + (0, 0, -.008), dau_don[1]], q)
    with k.theo("don"), k.chat("go-tron", co=.5):  # nửa cây tre dẹt, mắt tre nổi
        k.ong("#b8935a", [g3(q) for q in dong(17)], [.023 - .009 * abs(i - 8) / 8 for i in range(17)], 8, det=.6)
        for i in (4, 9, 15, 20):
            q, q2 = dong(25)[i], dong(25)[i + 1]
            k.ong("#8f6c3a", [g3(q), g3(q + (q2 - q) * .2)], .0225 - .008 * abs(i - 12) / 12, 8, det=.6)
    for kk, ten in ((1, "thung_truoc"), (-1, "thung_sau")):
        q = dau_don[kk] - huong * kk * .03
        X, Z, Y = q[0], -q[1], .30
        with k.theo(ten):
            with k.chat("go-tron", co=.4):
                for i in range(4):  # quang mây: bốn sợi từ đầu đòn, vòng qua đáy thúng
                    a = i * tau / 4 + .5
                    s, c = sin(a), cos(a)
                    k.ong("#9c7a48", [(X, q[2] + .022, Z), (X + s * .012, q[2] - .05, Z + c * .012), (X + s * .205, Y + .150, Z + c * .205), (X + s * .196, Y + .06, Z + c * .196), (X + s * .11, Y - .010, Z + c * .11), (X, Y - .012, Z)], .0048, 4)
                k.ong("#8a6a3c", [(X, q[2] + .026, Z), (X, q[2] - .055, Z)], [.012, .010], 6)
                k.vanh("#8a6a3c", X, Y - .010, Z, .112, .005, canh=20, ngang=5)
                # thúng đan: nan ngang nan dọc so le
                m, V, C = 32, [], []
                hang = [(0, .105), (.008, .128), (.030, .158), (.052, .174), (.074, .184), (.096, .191), (.118, .196), (.138, .199)]
                for i, (h, r) in enumerate(hang):
                    for j in range(m):
                        a, le = tau * j / m, ((i + j) % 2)
                        rr = r + (.0032 if le else -.0022)
                        V.append((X + sin(a) * rr, Y + h, Z + cos(a) * rr))
                        C.append(ma_mau("#c49a5c" if le else "#94703c") * (1 + .06 * sin(j * 3.1 + i)))
                F = [[i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j] for i in range(len(hang) - 1) for j in range(m)]
                k.them(V, F + [list(range(m))[::-1]], np.array(C))
                k.vanh("#8a6636", X, Y + .140, Z, .199, .0095, canh=24, ngang=5)
                k.tien("#6f5430", [(Y + .085, .176), (Y + .136, .192)], 24, tam=(X, Z), dau=False)
                k.tru("#5d4628", X, Y + .078, Z, .18, .18, .01, 24)
            rnd = np.random.default_rng(3 + kk)
            rai = lambda n, r0: [(r0 * math.sqrt((i + .4) / n) * cos(i * 2.4), r0 * math.sqrt((i + .4) / n) * sin(i * 2.4)) for i in range(n)]
            if kk == 1:  # thúng trước: cà chua, cải bẹ, hành
                with k.chat("nhua"):
                    for i, (gx, gz) in enumerate(rai(9, .098)):
                        r = rnd.uniform(.031, .038)
                        k.cau(("#a83420", "#b5472a", "#9c2f1e", "#bb6a34")[i % 4], X + gx + .055, Y + .118 + r * .5 + .03 * (1 - math.hypot(gx, gz) / .11), Z + gz * .9 + .055, r, r * .86, r, 1)
                with k.chat("vai-nhuom", co=.5):
                    for b in range(2):
                        gx, gz = -.085 + .035 * b, -.03 - .035 * b
                        for i in range(7):
                            a = i * 2.4
                            h = np.array([sin(a) * .55 - .3, .75, cos(a) * .55 - .2])
                            k.la(("#5f7d38", "#74914a", "#4f6d30")[i % 3], (X + gx, Y + .105, Z + gz), h, rnd.uniform(.12, .17), .042, "#8ba45c", .3, dot=3, phap=(sin(a), .4, cos(a)), len_=(sin(a), 0, cos(a)))
                        k.cau("#c9cfa4", X + gx, Y + .118, Z + gz, .024, .03, .024, 1)
            else:  # thúng sau: xoài
                with k.chat("nhua"):
                    for i, (gx, gz) in enumerate(rai(12, .145)):
                        k.cau(("#c79a3a", "#a9a044", "#bf8a30", "#8f9a45")[i % 4], X + gx, Y + .122 + .035 * (1 - math.hypot(gx, gz) / .16), Z + gz, .030, .029, .047, 1, xoay_=(rnd.uniform(-.3, .3), rnd.uniform(0, 3), 0))
    nv.nhap(k, giu=.72)
    nv.dung_xuong()

    def ganh(p, lac, nhun=0):
        v = p.bien("nguc") @ Vector(giua)
        p.dat("don", Matrix.Translation(v - Vector(giua) + Vector((0, 0, nhun))))
        p.xoay("thung_truoc", lac, lac * .4)
        p.xoay("thung_sau", -lac * .8, lac * .4)
        p.voi("bap_tay_P", "cang_tay_P", p.bien("don") @ Vector(giua + huong * .30 + (0, 0, -.014)), (-.8, .2, -1))
        xoay_co_tay(p, "P", CAN, huong)

    def toc(p, t, bien=.03):
        p.xoay("toc_1", bien * sin(tau * t - .8), 0, bien * .6 * sin(tau * t))
        p.xoay("toc_2", bien * 1.5 * sin(tau * t - 1.6), 0, bien * sin(tau * t - .8))

    def dung(p, t):
        tho(p, t, (1, 0))
        toc(p, t)
        ganh(p, .015 * sin(tau * t))

    def di(p, t):
        buoc_di(p, t, .165, (1, 0), .018)
        toc(p, 2 * t % 1, .04)
        ganh(p, .06 * sin(tau * t), .012 * cos(2 * tau * t - .5))

    def vay(p, t):
        tho(p, t, (1, 0))
        toc(p, t)
        gio = muot(0, .16, t) - muot(.84, 1, t)
        ganh(p, .015 * sin(tau * t))
        p.xoay("dau", .02, .08 * gio, .16 * gio)
        nghi_ = p.bien("cang_tay_T") @ Vector(ben(1, LONG_TAY))
        cao = Vector((.44 + .06 * sin(tau * 5 * t), -.20, 1.50))
        d_ = nghi_.lerp(cao, gio)
        d_.y -= .14 * sin(pi * gio)
        p.voi("bap_tay_T", "cang_tay_T", d_, (.6, .5, -1))
        xoay_co_tay(p, "T", (-1, 0, 0), (0, -1, 0), False, gio)
        cuoi = muot(.25, .32, t) - muot(.70, .78, t)
        for _, n in HAI_BEN:
            p.gian(f"mat_{n}", 1, 1 - .35 * cuoi)

    nv.ghi("Dung tho", dung, 72, 2)
    nv.ghi("Ganh hang", di, 26)
    nv.ghi("Vay tay", vay, 72)
    nv.luu()


# ----- Cậu bé chăn trâu -----
def cau_be_chan_trau():
    M, D = MAU_BE, 1.17
    HINH_DAU[:] = (1.05, .90, 1.0)
    CAO_MAT[0] = 1.602
    nn = nap_nguoi()
    mat_be()
    toc_ba_chom()
    BE[0] = .88
    NAM.clear(), NAM.add(0), NAM.add(1)
    nn.tay("tay-be", [(1.2, .055), (1.14, .058), (1.085, .062)], da_tu=1.2)
    nv = NhanVatThat("Cau be chan trau", "dan-lang-que/cau-be-chan-trau", .70)
    SAO = (-.6, 0, .5)
    nv.xuong = {**xuong_nguoi(D), "sao": (SAO, (-.45, 0, .5), "goc")}
    manh_nguoi(nv, M, ["dau-be", "mat-be", "toc-ba-chom", "ao-thun", "tay-be", "quan-dui"], D, True, ("cao-su",), {"dau-be": .85, "ao-thun": .85}, 1.27)
    # Sáo trúc: lúc nghỉ nằm ngang bên phải
    k = Khoi("sao")
    with k.theo("sao"), k.chat("go-tron", co=.3, huong="x"):
        k.ong("#b08d4e", [(-.6 + x, .5, 0) for x in np.linspace(-.44, .09, 14)], [.0125 if i not in (4, 9) else .0140 for i in range(14)], 9)
        for x in (-.38, -.05, .06):
            k.ong("#6d3f28", [(-.6 + x, .5, 0), (-.592 + x, .5, 0)], .0133, 9)
        for x in (0, -.12, -.15, -.18, -.24, -.27, -.30):
            k.cau("#1d140d", -.6 + x, .5118, 0, .0042, .0014, .0042, 1)
    nv.nhap(k)
    nv.dung_xuong()

    def cam_sao(p):
        """Sáo cầm dọc trong tay phải."""
        m = p.bien("cang_tay_P")
        doc = m.to_3x3() @ Vector(CAN)
        p.dat("sao", nam_que(m @ Vector(ben(-1, LONG_TAY)) + doc * .20, doc, (0, .25, 1), SAO, (1, 0, 0), (0, 0, 1)))

    def thoi_sao(p, t, dau=True):
        h = sin(tau * t)
        if dau:
            p.xoay("dau", .06 + .03 * sin(2 * tau * t), .07 * h, -.12 + .07 * h)
        mieng = p.bien("dau") @ Vector((0, -.140, 1.514))
        truc = (p.bien("dau").to_3x3() @ Vector((1, .12, .10))).normalized()
        m = nam_que(mieng, truc, (0, -.5, 1), SAO, (1, 0, 0), (0, 0, 1))
        p.dat("sao", m)
        for n, x, k_ in (("T", -.135, (1, .1, -1)), ("P", -.27, (-1, .1, -1))):
            p.voi(f"bap_tay_{n}", f"cang_tay_{n}", m @ Vector((-.6 + x, 0, .497)), k_)
            xoay_co_tay(p, n, CAN, truc)

    def dung(p, t):
        tho(p, t)
        cam_sao(p)

    def di(p, t):
        buoc_di(p, t, .20, nhun=.020)
        cam_sao(p)

    def thoi(p, t):
        h = sin(tau * t)
        p.gian("nguc", 1 + .012 * sin(2 * tau * t), 1 + .008 * sin(2 * tau * t))
        p.xoay("hong", 0, .035 * h)
        p.doi("goc", .015 * h, 0, -.012 - .008 * cos(2 * tau * t))
        for s, n in HAI_BEN:
            p.voi(f"dui_{n}", f"cang_chan_{n}", ben(s, CO_CHAN), (0, -1, 0))
            nhip = max(0, sin(2 * tau * t * 2)) if s < 0 else 0  # gõ mũi chân theo nhịp
            p.huong(f"ban_chan_{n}", -.28 * nhip)
        thoi_sao(p, t)
        nham = muot(.15, .22, t) - muot(.80, .88, t)
        for _, n in HAI_BEN:
            p.gian(f"mat_{n}", 1, 1 - .85 * nham)

    def cuoi(p, t):
        """Ngồi dạng chân trên lưng trâu, vừa đung đưa chân vừa thổi sáo."""
        h = sin(tau * t)
        p.xoay("hong", .02, .03 * h)
        p.gian("nguc", 1 + .012 * sin(2 * tau * t), 1)
        for s, n in HAI_BEN:
            p.xoay(f"dui_{n}", -.95, s * -.62, s * .25)
            p.xoay(f"cang_chan_{n}", 1.0 + .16 * sin(tau * t + (0 if s > 0 else pi)), s * .45)
            p.xoay(f"ban_chan_{n}", .25)
        thoi_sao(p, t)
        chop_mat(p, t, (.4, .8))

    nv.ghi("Dung tho", dung, 72, 2)
    nv.ghi("Di bo", di, 24)
    nv.ghi("Thoi sao", thoi, 96, 2)
    nv.ghi("Cuoi trau thoi sao", cuoi, 72, 2)
    nv.luu()


# ===================================================================
#                              CON VẬT
# ===================================================================
@contextmanager
def gan_bo_phan(k, **xuong):
    """Trong lúc con_vat dựng thú: mỗi bộ phận nó gọi (tai, sung, mat, mo, canh_gap...) được gắn vào xương riêng.

    xuong: {tên hàm trong con_vat: tên xương, hàm trọng số, hoặc hàm(tham số) -> một trong hai thứ đó nếu tên bắt đầu bằng "_"}."""
    cu = {}

    def boc(f, x, dong_):
        def g(k_, *a, **kw):
            with k.theo(x(*a) if dong_ else x):
                return f(k_, *a, **kw)
        return g
    for ten, x in xuong.items():
        t = ten.lstrip("_")
        cu[t] = getattr(cv, t)
        setattr(cv, t, boc(cu[t], x, ten[0] == "_"))
    yield k
    for t, f in cu.items():
        setattr(cv, t, f)


def hai_ben(ten, trong=None):
    """Trọng số hai xương trái phải theo dấu x; phần gần trục (|x| < trong[0]) thuộc xương trong[2]."""
    def f(V):
        q = np.ones(len(V)) if trong is None else len_xuong(trong[0], trong[1], np.abs(V[:, 0]))
        w = {f"{ten}_T": q * (V[:, 0] > 0), f"{ten}_P": q * (V[:, 0] <= 0)}
        return w if trong is None else w | {trong[2]: 1 - q}
    return f


def ham_mieng(k, tram, mau_, trong="#7a3a38", luoi=None):
    """Hàm dưới rời: há miệng thì hạ xuống, thấy khoang miệng và lưỡi. tram như loft: (y, z, rong, tren, duoi)."""
    with k.theo("ham"):
        V, F = cv.loft(tram, 12, 2)
        t = np.array(tram)
        giua_ = np.interp(V[:, 2], t[:, 1], t[:, 0])
        len_ = len_xuong(.001, .004, V[:, 1] - giua_)[:, None]
        k.them(V, F, ma_mau(mau_) * (1 - len_) + ma_mau(trong) * len_, uv=V[:, [0, 2]])


def buoc_bon_chan(p, t, chan, sai, nhac, nhun, le=(0, .5, .25, .75)):
    """chan: [(xương trên, xương dưới, đích, hướng khớp), ...] theo thứ tự trước T, trước P, sau T, sau P."""
    p.doi("goc", z=-nhun + nhun * .6 * cos(2 * tau * t))
    for (tren, duoi, c, k), l in zip(chan, le):
        f = (t + l) % 1
        if f < .6:
            y, z = -sai + 2 * sai * f / .6, 0
        else:
            u = (f - .6) / .4
            y, z = sai - 2 * sai * muot(0, 1, u), nhac * sin(pi * u)
        p.voi(tren, duoi, (c[0], c[1] + y, c[2] + z), k)


def xuong_chan(x, CT, CS, huong):
    """Xương bốn chân và danh sách chan cho buoc_bon_chan. CT, CS: khớp trên, giữa, dưới của chân trước, chân sau."""
    chan = []
    for (ten, c, cha), h in zip((("truoc", CT, "nguc"), ("sau", CS, "hong")), huong):
        for s, n in HAI_BEN:
            q = [(s * d[0], d[1], d[2]) for d in c]
            x[f"{ten}_tren_{n}"] = (q[0], q[1], cha)
            x[f"{ten}_duoi_{n}"] = (q[1], q[2], f"{ten}_tren_{n}")
            chan.append((f"{ten}_tren_{n}", f"{ten}_duoi_{n}", q[2], h))
    return chan


def chan_thu(k, dung, x, y, z, goi, mem, sau=None):
    """Bốn chân từ hàm dựng một chân `dung`. goi: độ cao khớp giữa; sau(y): độ lệch z của chân sau cho ra khuỷu nhượng."""
    for ten, zz in (("truoc", z[0]), ("sau", z[1])):
        for s, n in HAI_BEN:
            def w(V, ten=ten, n=n):
                q = len_xuong(goi - mem, goi + mem, V[:, 1])
                return {f"{ten}_tren_{n}": q, f"{ten}_duoi_{n}": 1 - q}
            i = len(k.V)
            with k.theo(w), k.tai(s * x, y, zz):
                dung()
            if ten == "sau" and sau:
                for V in k.V[i:]:
                    V[:, 2] += sau(V[:, 1])


def tam_mat(k):
    """Tâm mắt trái đo từ hình (con_vat.py có chỉnh thì xương vẫn đúng chỗ)."""
    P = np.concatenate([V[V[:, 0] > 0] for V, (_, _, w) in zip(k.V, k.W) if "mat_T" in w])
    return (P.min(0) + P.max(0)) / 2


def mat_xuong(k, cao):
    """Xương hai mắt; cao: chiều dài xương."""
    x, y, z = tam_mat(k)
    return {f"mat_{n}": ((s * x, -z, y), (s * x, -z, y + cao), "dau") for s, n in HAI_BEN}


# ----- Con trâu -----
def trau():
    nv = NhanVatThat("Con trau", "dan-lang-que/trau", .995)
    k = Khoi("trau")
    than = chuoi([("hong", None), ("nguc", lambda V: len_xuong(-.25, .3, V[:, 2])), ("co", lambda V: len_xuong(.62, .98, V[:, 2] + (V[:, 1] - 1.2) * .25)),
                  ("dau", lambda V: len_xuong(.96, 1.10, V[:, 2]) * np.maximum(len_xuong(1.10, 1.24, V[:, 1]), len_xuong(1.14, 1.24, V[:, 2])))])
    duoi_ = chuoi([("duoi_1", None), ("duoi_2", lambda V: len_xuong(1.05, .85, V[:, 1]))])
    long_ = "#665d57"
    tai_ = hai_ben("tai", (.15, .22, "dau"))

    def w(V):  # đuôi nằm hẳn phía sau mông, còn lại là thân
        return duoi_(V) if V[:, 2].max() < -.98 else than(V)
    with k.theo(w), gan_bo_phan(k, tai=tai_, sung="dau", mat=hai_ben("mat")):
        cv.trau_nuoc(k, nen=long_, o="goc", tg=4600, toi="#3d3632", c_sung="#4b443f")
        with k.chat("long", co=1.1):
            ham_mieng(k, [(1.170, 1.22, .05, .02, .05), (1.142, 1.34, .074, .02, .057), (1.116, 1.45, .074, .018, .052), (1.104, 1.52, .056, .014, .040), (1.102, 1.55, .03, .008, .022)], "#4b433d")
    # Dây chão xỏ mũi vòng qua gáy
    with k.theo("dau"), k.chat("long", co=.4):
        k.ong("#a58550", [(.036 * sin(a), 1.128 - .034 * cos(a) * (cos(a) > -2), 1.585 + .020 * cos(a)) for a in np.linspace(0, tau, 13)], .0075, 5)
        vong = [(.142 * sin(a), 1.262 + (.112 if cos(a) > 0 else .140) * cos(a), 1.335) for a in np.linspace(0, tau, 25)]
        k.ong("#a58550", vong, .0095, 5)
        for s in (1, -1):
            k.ong("#a58550", [(s * .140, 1.262, 1.335), (s * .172, 1.33, 1.20), (s * .192, 1.43, 1.05), (s * .13, 1.535, .98), (0, 1.555, .965)], .0095, 5)
    nhuong = lambda y: -.075 * np.exp(-((y - .42) / .16) ** 2) + .03 * np.exp(-((y - .72) / .14) ** 2)
    chan_thu(k, lambda: cv.chan_trau(k, nen=long_, o="goc", tg=900, bung="#8d8076", mong="#2a2623"), .30, .75, (.65, -.65), .39, .09, nhuong)
    nv.nhap(k)
    x = {
        "goc": ((0, .2, 0), (0, .2, .2), None), "hong": ((0, 1.0, 1.15), (0, .1, 1.15), "goc"), "nguc": ((0, .10, 1.15), (0, -.60, 1.18), "hong"),
        "co": ((0, -.70, 1.20), (0, -1.0, 1.36), "nguc"), "dau": ((0, -1.02, 1.40), (0, -1.55, 1.13), "co"), "ham": ((0, -1.20, 1.19), (0, -1.55, 1.08), "dau"),
        "duoi_1": ((0, 1.03, 1.40), (0, 1.18, .98), "hong"), "duoi_2": ((0, 1.18, .98), (0, 1.20, .40), "duoi_1"), **mat_xuong(k, .04),
    }
    chan = xuong_chan(x, [(.30, -.65, .80), (.30, -.645, .39), (.30, -.66, .07)], [(.30, .63, .80), (.30, .72, .41), (.30, .64, .07)], ((0, -1, 0), (0, 1, 0)))
    for s, n in HAI_BEN:
        x[f"tai_{n}"] = ((s * .165, -1.0, 1.42), (s * .43, -.93, 1.37), "dau")
    nv.xuong = x
    nv.dung_xuong()

    def duoi(p, t, k=1):
        p.xoay("duoi_1", .08, .30 * k * sin(tau * t), 0)
        p.xoay("duoi_2", 0, .45 * k * sin(tau * t - .9), 0)

    def dung(p, t):
        h = sin(tau * t)
        p.gian("nguc", 1 + .014 * h, 1)
        p.xoay("co", .02 * h, 0, .04 * h)
        p.xoay("dau", .03 * sin(tau * t - .6), .03 * h, .05 * h)
        p.xoay("ham", .09 * max(0, sin(3 * tau * t)))
        duoi(p, 2 * t)
        for s, n in HAI_BEN:
            vay = max(0, 1 - abs(t - .35) / .10) * sin(60 * t)
            p.xoay(f"tai_{n}", 0, s * .14 * h, s * .35 * vay)
        chop_mat(p, t, (.30, .75))

    def di(p, t):
        buoc_bon_chan(p, t, chan, .19, .10, .030)
        p.xoay("hong", 0, .025 * sin(tau * t), .03 * sin(tau * t))
        p.xoay("co", .05 + .05 * sin(2 * tau * t), 0, -.03 * sin(tau * t))
        p.xoay("dau", .04 * sin(2 * tau * t - .8))
        duoi(p, t, .7)
        for s, n in HAI_BEN:
            p.xoay(f"tai_{n}", 0, s * .16 * sin(2 * tau * t - 1))

    def an_co(p, t):
        cui = muot(0, .20, t) - muot(.82, 1, t)
        nhai = max(0, sin(tau * 7 * t)) * cui
        p.doi("goc", y=-.05 * cui, z=-.05 * cui)
        p.xoay("nguc", .20 * cui)
        for tren, d_, c, k in chan:
            p.voi(tren, d_, c, k)
        p.xoay("co", 1.0 * cui, 0, .10 * cui * sin(tau * 2 * t))
        p.xoay("dau", .18 * cui + .05 * nhai, 0, .10 * cui * sin(tau * 2 * t - .4))
        p.xoay("ham", .16 * nhai)
        duoi(p, 2 * t)
        chop_mat(p, t, (.45, .7))

    nv.ghi("Dung tho", dung, 96, 2)
    nv.ghi("Di", di, 36)
    nv.ghi("Gam co", an_co, 120, 2)
    nv.luu()


# ----- Gà trống -----
def ga_trong():
    nv = NhanVatThat("Ga trong", "dan-lang-que/ga-trong", 1.0)
    k = Khoi("ga-trong")
    than = chuoi([("hong", None), ("co", lambda V: len_xuong(.36, .45, V[:, 1]) * (V[:, 2] > .02)), ("dau", lambda V: len_xuong(.575, .610, V[:, 1]) * (V[:, 2] > .02))])
    dem = [0]

    def mo_(V):  # con_vat.mo dựng mỏ trên trước, mỏ dưới sau
        dem[0] += 1
        return {"ham" if dem[0] == 2 else "dau": np.ones(len(V))}
    with k.theo(than), gan_bo_phan(k, mat=hai_ben("mat"), mao_ga="dau", mo=mo_, _canh_gap=lambda m, *a: "canh_T" if m(0, 0, 0)[0] > 0 else "canh_P",
                                   duoi_ga_trong=chuoi([("duoi_1", None), ("duoi_2", lambda V: len_xuong(-.27, -.42, V[:, 2]))])):
        cv.gia_cam(k, "trong", o="goc", y=.305, nen="#8a3a1c", c_canh=("#94401d", "#1d3a34"), c_co=("#c9702a", "#e0a648"), mo_mau="#b08a4a", tg=2600)
    for s, n in HAI_BEN:
        def w(V, n=n):
            a, b = len_xuong(.155, .185, V[:, 1]), len_xuong(.030, .018, V[:, 1])
            return {f"dui_{n}": a, f"cang_{n}": (1 - a) * (1 - b), f"ban_chan_{n}": (1 - a) * b}
        with k.theo(w):
            with k.chat("vay", co=.26):  # đùi phủ lông, thắt lại ở khuỷu
                V, F = cv.loft([(s * .056, .275, .012, .030, .036, .040), (s * .056, .235, .008, .036, .042, .044), (s * .057, .200, -.002, .027, .030, .030), (s * .058, .170, -.008, .0150, .016, .016), (s * .058, .155, -.008, .0095, .010, .010)], 12, 2)
                k.them(V, F, "#5e2a18", uv=np.c_[V[:, 0] + V[:, 2], V[:, 1]])
            with k.chat("son"):
                cv.chan_chim(k, s * .058, -.004, .170, .0118, .078, c="#b98f42", y0=0, goi=-.006)
                k.ong("#8a7a5a", [(s * .058, .062, -.012), (s * .056, .064, -.030), (s * .055, .074, -.044)], [.007, .0045, .001], 6)
    nv.nhap(k, doi_chat={"da-nguoi": "son"})
    x = {
        "goc": ((0, 0, 0), (0, 0, .1), None), "hong": ((0, .06, .29), (0, -.07, .33), "goc"), "co": ((0, -.125, .38), (0, -.165, .58), "hong"),
        "dau": ((0, -.165, .60), (0, -.18, .70), "co"), "ham": ((0, -.215, .621), (0, -.27, .612), "dau"),
        "duoi_1": ((0, .19, .40), (0, .33, .58), "hong"), "duoi_2": ((0, .33, .58), (0, .52, .55), "duoi_1"), **mat_xuong(k, .012),
    }
    for s, n in HAI_BEN:
        x[f"canh_{n}"] = ((s * .10, -.06, .355), (s * .115, .12, .32), "hong")
        x[f"dui_{n}"] = ((s * .056, -.010, .255), (s * .058, .010, .168), "goc")
        x[f"cang_{n}"] = ((s * .058, .010, .168), (s * .058, .004, .020), f"dui_{n}")
        x[f"ban_chan_{n}"] = ((s * .058, .004, .020), (s * .058, -.07, .010), f"cang_{n}")
    nv.xuong = x
    nv.dung_xuong()

    def dung(p, t):
        h = sin(tau * t)
        ngo = muot(.18, .22, t) - muot(.48, .52, t)
        ngo2 = muot(.60, .64, t) - muot(.88, .92, t)
        p.gian("hong", 1 + .015 * h, 1 + .015 * h)
        p.xoay("co", .03 * h, 0, .18 * (ngo - ngo2))
        p.xoay("dau", 0, .10 * (ngo2 - ngo), .38 * (ngo - ngo2))
        p.xoay("duoi_1", .03 * h)
        p.xoay("duoi_2", .05 * sin(tau * t - .8))
        chop_mat(p, t, (.36, .76))

    def di(p, t):
        p.doi("goc", z=-.008 + .006 * cos(2 * tau * t))
        gat = sin(2 * tau * t)
        p.doi("co", 0, -.022 * gat, 0)
        p.xoay("co", .16 * gat)
        p.xoay("dau", -.16 * gat)
        p.xoay("duoi_1", .05 * sin(2 * tau * t - .8))
        p.xoay("duoi_2", .08 * sin(2 * tau * t - 1.6))
        for (s, n), le in zip(HAI_BEN, (0, .5)):
            f = (t + le) % 1
            if f < .5:
                y, z, g = -.055 + .22 * f, 0, 0
            else:
                u = (f - .5) * 2
                y, z, g = .055 - .11 * muot(0, 1, u), .055 * sin(pi * u), .9 * sin(pi * u)
            p.voi(f"dui_{n}", f"cang_{n}", (s * .058, .004 + y, .020 + z), (0, 1, .2))
            p.huong(f"ban_chan_{n}", g)

    def gay(p, t):
        lay = muot(.02, .16, t) - muot(.18, .30, t)
        gay_ = muot(.20, .32, t) - muot(.78, .92, t)
        rung = sin(tau * 14 * t) * gay_
        dap = (muot(.03, .08, t) - muot(.18, .26, t)) * (.5 + .5 * sin(tau * 14 * t))
        p.xoay("hong", .16 * lay - .30 * gay_)
        p.xoay("co", .30 * lay - .22 * gay_ + .012 * rung)
        p.gian("co", 1 - .04 * gay_, 1 + .16 * gay_ - .06 * lay)
        p.xoay("dau", -.10 * lay - .26 * gay_)
        p.xoay("ham", .62 * gay_ * (1 - .25 * muot(.55, .70, t)) + .03 * rung)
        p.xoay("duoi_1", -.12 * lay + .22 * gay_)
        p.xoay("duoi_2", .10 * gay_ + .02 * rung)
        for s, n in HAI_BEN:
            p.xoay(f"canh_{n}", .55 * dap, 0, -s * (1.0 * dap + .10 * gay_))
            p.voi(f"dui_{n}", f"cang_{n}", (s * .058, .004, .020), (0, 1, .2))
            p.huong(f"ban_chan_{n}")
            p.gian(f"mat_{n}", 1, 1 - .85 * gay_)

    nv.ghi("Dung tho", dung, 72)
    nv.ghi("Di", di, 24)
    nv.ghi("Gay", gay, 72)
    nv.luu()


# ----- Con vịt -----
def vit():
    nv = NhanVatThat("Con vit", "dan-lang-que/vit", 1.10)
    k = Khoi("vit")
    than = chuoi([("hong", None), ("duoi", lambda V: len_xuong(-.16, -.25, V[:, 2])), ("co", lambda V: len_xuong(M[0] - .21, M[0] - .11, V[:, 1]) * (V[:, 2] > .02)), ("dau", lambda V: len_xuong(M[0] - .055, M[0] - .022, V[:, 1]) * (V[:, 2] > .02))])
    dem, M = [0], [.506]  # M: độ cao mắt
    thu_ = Khoi("thu")
    with gan_bo_phan(thu_, mat=hai_ben("mat")):
        cv.gia_cam(thu_, "vit", o="goc", y=.232, tg=400)
    M[0] = tam_mat(thu_)[1]

    def mo_(V):
        dem[0] += 1
        return {"ham" if dem[0] == 2 else "dau": np.ones(len(V))}
    with k.theo(than), gan_bo_phan(k, mat=hai_ben("mat"), mo=mo_, duoi_chim="duoi", _canh_gap=lambda m, *a: "canh_T" if m(0, 0, 0)[0] > 0 else "canh_P"):
        cv.gia_cam(k, "vit", o="goc", y=.232, nen="#efe9da", toi="#cfc6b2", mo_mau="#cf8a35", tg=3600)
    for s, n in HAI_BEN:
        def w(V, n=n):
            a, b = len_xuong(.095, .125, V[:, 1]), len_xuong(.030, .018, V[:, 1])
            return {f"dui_{n}": a, f"cang_{n}": (1 - a) * (1 - b), f"ban_chan_{n}": (1 - a) * b}
        with k.theo(w):
            with k.chat("vay", co=.26):
                V, F = cv.loft([(s * .060, .190, .006, .036, .044, .044), (s * .061, .155, .002, .032, .038, .036), (s * .062, .125, -.004, .019, .021, .021), (s * .062, .108, -.006, .0100, .011, .011)], 12, 2)
                k.them(V, F, "#e6decb", uv=np.c_[V[:, 0] + V[:, 2], V[:, 1]])
            with k.chat("son"):
                cv.chan_chim(k, s * .062, 0, .118, .0105, .082, c="#cc7f30", y0=0, mang=True, goi=-.004)
    nv.nhap(k, doi_chat={"vay": "vay-nhuom", "la-xanh": "la-xanh-nhuom"})
    x = {
        "goc": ((0, .02, 0), (0, .02, .08), None), "hong": ((0, .08, .22), (0, -.08, .23), "goc"), "co": ((0, -.17, M[0] - .19), (0, -.18, M[0] - .05), "hong"),
        "dau": ((0, -.17, M[0] - .04), (0, -.19, M[0] + .05), "co"), "ham": ((0, -.245, M[0] - .032), (0, -.34, M[0] - .045), "dau"), "duoi": ((0, .19, .27), (0, .33, .30), "hong"), **mat_xuong(k, .012),
    }
    for s, n in HAI_BEN:
        x[f"canh_{n}"] = ((s * .105, -.055, .262), (s * .12, .12, .24), "hong")
        x[f"dui_{n}"] = ((s * .060, -.004, .180), (s * .062, .006, .115), "goc")
        x[f"cang_{n}"] = ((s * .062, .006, .115), (s * .062, .000, .020), f"dui_{n}")
        x[f"ban_chan_{n}"] = ((s * .062, .000, .020), (s * .062, -.07, .010), f"cang_{n}")
    nv.xuong = x
    nv.dung_xuong()

    def dung(p, t):
        h = sin(tau * t)
        ngo = muot(.15, .25, t) - muot(.45, .55, t)
        p.gian("hong", 1 + .015 * h, 1 + .010 * h)
        p.xoay("co", .04 * h, 0, .25 * ngo)
        p.xoay("dau", 0, -.22 * ngo, .30 * ngo)
        ve = muot(.62, .66, t) - muot(.82, .86, t)
        p.xoay("duoi", 0, 0, .45 * ve * sin(tau * 10 * t))
        chop_mat(p, t, (.35, .8))

    def lach_bach(p, t):
        h = sin(tau * t)
        p.doi("goc", .012 * h, 0, -.012 + .008 * cos(2 * tau * t))
        p.xoay("hong", .03 * cos(2 * tau * t), .15 * h, .10 * cos(tau * t))
        p.xoay("co", .06 * sin(2 * tau * t), -.10 * h, -.08 * cos(tau * t))
        p.xoay("dau", -.05 * sin(2 * tau * t), -.05 * h)
        p.xoay("duoi", 0, 0, .35 * sin(tau * t - .5))
        for (s, n), le in zip(HAI_BEN, (0, .5)):
            f = (t + le) % 1
            if f < .5:
                y, z, g = -.045 + .18 * f, 0, 0
            else:
                u = (f - .5) * 2
                y, z, g = .045 - .09 * muot(0, 1, u), .036 * sin(pi * u), .7 * sin(pi * u)
            p.voi(f"dui_{n}", f"cang_{n}", (s * .062, y, .020 + z), (0, 1, .2))
            p.huong(f"ban_chan_{n}", g)
            p.xoay(f"canh_{n}", 0, 0, -s * (.08 + .06 * cos(2 * tau * t)))

    def vay_canh(p, t):
        mo = muot(.06, .20, t) - muot(.74, .90, t)
        dap = sin(tau * 9 * t)
        keu = mo * max(0, sin(tau * 4 * t))
        p.xoay("hong", -.38 * mo)
        p.xoay("co", .10 * mo + .04 * dap * mo)
        p.gian("co", 1, 1 + .08 * mo)
        p.xoay("dau", .14 * mo - .12 * keu)
        p.xoay("ham", .38 * keu)
        p.xoay("duoi", .1 * mo, 0, .3 * mo * dap)
        for s, n in HAI_BEN:
            p.xoay(f"canh_{n}", mo * (.45 + .60 * dap), 0, -s * 1.25 * mo)
            p.voi(f"dui_{n}", f"cang_{n}", (s * .062, 0, .020), (0, 1, .2))
            p.huong(f"ban_chan_{n}")
        chop_mat(p, t, (.5,))

    nv.ghi("Dung tho", dung, 84)
    nv.ghi("Di lach bach", lach_bach, 20)
    nv.ghi("Vay canh", vay_canh, 72)
    nv.luu()


# ----- Chó cỏ -----
def cho_co():
    nv = NhanVatThat("Cho co", "dan-lang-que/cho-co", .915)
    k = Khoi("cho-co")
    V_ = "#c08a4e"
    than = chuoi([("hong", None), ("nguc", lambda V: len_xuong(-.08, .10, V[:, 2])), ("co", lambda V: len_xuong(.56, .67, V[:, 1]) * (V[:, 2] > .2)),
                  ("dau", lambda V: np.maximum(len_xuong(.70, .755, V[:, 1]), len_xuong(.395, .43, V[:, 2]) * (V[:, 1] > .66)) * (V[:, 2] > .2))])
    with k.theo(than), gan_bo_phan(k, mat=hai_ben("mat"), tai=hai_ben("tai", (.03, .055, "dau")), rau="dau", tum_long="nguc", _duoi_long=lambda *a: chuoi([
            ("duoi_1", None), ("duoi_2", lambda V: len_xuong(.59, .66, V[:, 1])), ("duoi_3", lambda V: len_xuong(.70, .78, V[:, 1]) * len_xuong(-.46, -.40, V[:, 2]))])):
        cv.cho_ta(k, V_, [((0, .36, .1), (.09, .06, .4), "#e6d6bc", .4), ((0, .42, .3), (.07, .15, .07), "#eadcc4", .4), ((0, .70, .56), (.045, .05, .09), "#4d3a30", .5),
                          ((0, .6, -.1), (.05, .06, .38), "#8f5f34", .6), ((.045, .72, .42), (.03, .03, .05), "#dcc39e", .5), ((.043, .803, .45), (.014, .009, .02), "#e2cba6", .4)], o="goc", tg=4600)
        for V, C, (_, _, w) in zip(k.V, k.C, k.W):  # đuôi vàng, chỉ chóp hơi trắng
            if "duoi_1" in w:
                q = (len_xuong(-.36, -.31, V[:, 2]) * len_xuong(.74, .77, V[:, 1]))[:, None]
                C[:] = ma_mau(V_) * (1 - q) * (.85 + .15 * (V[:, 1:2] > .62)) + ma_mau("#e6d6bc") * q
        with k.chat("long", co=.7):
            ham_mieng(k, [(.700, .425, .030, .006, .020), (.692, .47, .029, .006, .017), (.688, .515, .023, .006, .012), (.688, .535, .010, .004, .007)], "#cdb693")
    with k.theo("luoi"), k.chat("nhua"):
        k.ong("#b8606a", [(0, .697, .44), (0, .698, .48), (0, .696, .515), (0, .690, .528)], [.013, .015, .013, .005], 8, det=.3)
    nhuong = lambda y: -.030 * np.exp(-((y - .15) / .055) ** 2) + .022 * np.exp(-((y - .27) / .07) ** 2)
    chan_thu(k, lambda: cv.chan_cho(k, nen=V_, ban="#e6d6bc", o="goc", tg=800), .088, .34, (.22, -.22), .17, .035, nhuong)
    nv.nhap(k, doi_chat={"cao-su": "nhua", "dong": "nhua", "men": "nhua", "vai": "long"})
    x = {
        "goc": ((0, .04, 0), (0, .04, .12), None), "hong": ((0, .28, .48), (0, 0, .48), "goc"), "nguc": ((0, 0, .48), (0, -.25, .52), "hong"),
        "co": ((0, -.30, .585), (0, -.33, .72), "nguc"), "dau": ((0, -.335, .735), (0, -.38, .86), "co"), "ham": ((0, -.425, .703), (0, -.54, .690), "dau"),
        "luoi": ((0, -.44, .697), (0, -.528, .690), "ham"), "duoi_1": ((0, .335, .535), (0, .42, .62), "hong"),
        "duoi_2": ((0, .42, .62), (.008, .44, .74), "duoi_1"), "duoi_3": ((.008, .44, .74), (.035, .30, .80), "duoi_2"), **mat_xuong(k, .02),
    }
    chan = xuong_chan(x, [(.088, -.22, .36), (.088, -.226, .175), (.088, -.222, .035)], [(.088, .20, .36), (.088, .246, .165), (.088, .222, .035)], ((0, -1, 0), (0, 1, 0)))
    for s, n in HAI_BEN:
        x[f"tai_{n}"] = ((s * .05, -.35, .803), (s * .088, -.345, .895), "dau")
    nv.xuong = x
    nv.dung_xuong()

    def vay_duoi(p, t, so, bien):
        for i in range(3):
            p.xoay(f"duoi_{i + 1}", 0, bien * (.5 + .25 * i) * sin(tau * so * t - i * .5), 0)

    def dung(p, t):
        h = sin(tau * t)
        tho_ = sin(tau * 4 * t)
        p.gian("nguc", 1 + .012 * tho_, 1)
        p.xoay("dau", .02 * tho_, .10 * h, .08 * h)
        p.xoay("ham", .14 + .05 * tho_)
        p.xoay("luoi", .10 * tho_)
        vay_duoi(p, t, 5, .45)
        for s, n in HAI_BEN:
            p.xoay(f"tai_{n}", 0, s * .06 * sin(tau * t - .8))
        chop_mat(p, t, (.3, .72))

    def chay(p, t):
        buoc_bon_chan(p, t, chan, .095, .06, .020, (0, .5, .5, 0))
        p.xoay("hong", .05 * sin(2 * tau * t))
        p.xoay("nguc", -.06 * sin(2 * tau * t))
        p.xoay("dau", .06 * sin(2 * tau * t - .5))
        p.xoay("ham", .18)
        p.xoay("luoi", .25 * sin(2 * tau * t - 1))
        vay_duoi(p, t, 1, .30)
        for s, n in HAI_BEN:
            p.xoay(f"tai_{n}", -.25 - .20 * sin(2 * tau * t - 1), 0)

    def sua(p, t):
        """Chúi người mừng chủ, sủa ba tiếng."""
        moi = muot(0, .15, t) - muot(.85, 1, t)
        gau = sum(max(0, 1 - abs(t - x_) / .055) for x_ in (.30, .48, .66))
        p.doi("goc", y=.02 * moi, z=-.02 * moi + .022 * gau)
        p.xoay("hong", .16 * moi - .05 * gau)
        for tren, d_, c, k in chan:
            truoc = tren.startswith("truoc")
            p.voi(tren, d_, (c[0] * (1 + .15 * moi), c[1] - (.05 * moi if truoc else 0), c[2]), k)
        p.xoay("co", -.12 * moi - .14 * gau)
        p.xoay("dau", -.08 * moi - .16 * gau, .10 * moi * sin(tau * t))
        p.xoay("ham", .10 + .42 * gau)
        p.xoay("luoi", -.2 * gau)
        vay_duoi(p, t, 9, .55)
        for s, n in HAI_BEN:
            p.xoay(f"tai_{n}", -.30 * gau, 0)
            p.gian(f"mat_{n}", 1, 1 - .5 * min(1, gau))

    nv.ghi("Dung tho", dung, 72)
    nv.ghi("Chay", chay, 14)
    nv.ghi("Sua mung", sua, 60)
    nv.luu()


TAT_CA = {"bac-nong-dan": bac_nong_dan, "co-gai-ganh-hang": co_gai_ganh_hang, "cau-be-chan-trau": cau_be_chan_trau,
          "trau": trau, "ga-trong": ga_trong, "vit": vit, "cho-co": cho_co}

if __name__ == "__main__":
    chon = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else CHON
    for ten in chon or TAT_CA:
        TAT_CA[ten]()
