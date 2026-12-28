"""Bộ dựng khối cho Làng mẫu: gom mặt theo vật liệu, tự trải UV theo mét thật, xuất .glb và .blend.

Trục như glTF: x sang phải, y lên trên, z ra phía trước (mặt tiền nhìn về +z). Đơn vị là mét.
Ảnh bề mặt nằm chung ở chat-lieu/, mỗi .glb chỉ trỏ tới đó nên nhẹ. Màu đỉnh dùng để nhuộm màu và làm bẩn chân tường.
"""
import json
import struct
import sys
from contextlib import contextmanager
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import kho  # noqa: E402

# tên vật liệu: (cỡ một lần lặp ảnh tính bằng mét, độ nhám, kim loại). Cỡ 0 là không có ảnh.
CHAT = {"voi": (3, 1, 0), "be-tong": (3, 1, 0), "gach": (1.35, 1, 0), "gach-san": (1.5, 1, 0), "gach-via": (2, 1, 0), "ngoi": (1.7, 1, 0), "ton": (2.4, 1, 1),
        "go": (1, 1, 0), "kim-loai": (1.6, 1, 0), "vai": (1.2, 1, 0), "tranh": (2, 1, 0), "da": (1.6, 1, 0), "vo-cay": (1.3, 1, 0), "nhua-duong": (4, 1, 0), "dat": (4, 1, 0), "la": (0, 1, 0),
        "nhua": (0, .45, 0), "da-nguoi": (0, .6, 0), "kinh": (0, .08, 0), "thep": (0, .3, .9), "den": (0, .5, 0), "nuoc": (0, .05, 0), "bien": (0, .5, 0)}
LA = ("la", "la-that")  # ảnh lá có phần trong suốt
rng = np.random.default_rng(2612)


def mau(h):
    """Mã màu #rrggbb sang màu tuyến tính."""
    if not isinstance(h, str):
        return np.asarray(h, float)
    c = np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])
    return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)


def dv(v):
    v = np.asarray(v, float)
    return v / max(np.linalg.norm(v), 1e-9)


class Khoi:
    def __init__(self, ten):
        self.ten, self.m, self.cham, self.san = ten, {}, [], []
        self.R, self.T = np.eye(3), np.zeros(3)
        self.nut, self.cac_nut = "", {}  # nút con để cử động: tên -> tâm xoay

    @contextmanager
    def tai(self, x=0, y=0, z=0, ry=0, rx=0, rz=0, s=1):
        cu = self.R, self.T
        a, b, c = np.radians([rx, ry, rz])
        Rx = np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])
        Ry = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]])
        Rz = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]])
        self.T = self.T + self.R @ np.array([x, y, z], float)
        self.R = self.R @ Ry @ Rx @ Rz * s
        yield self
        self.R, self.T = cu

    @contextmanager
    def bo_phan(self, ten, tam):
        """Phần cử động riêng (tay, chân, bánh xe), xoay quanh `tam`."""
        cu, self.nut = self.nut, ten
        self.cac_nut[ten] = self.R @ np.asarray(tam, float) + self.T
        yield self
        self.nut = cu

    def luoi(self, chat, P, F, c="#ffffff", N=None, uv=None, doc=None):
        """P: đỉnh, F: mặt (3 hoặc 4 đỉnh). N để trống thì mặt phẳng. doc: hướng thớ gỗ."""
        P, S = np.asarray(P, float), CHAT[chat][0] or 1
        C = mau(c)
        C = np.broadcast_to(C, P.shape)
        W = P @ self.R.T + self.T
        R0 = self.R / np.cbrt(np.linalg.det(self.R))
        b = self.m.setdefault((self.nut, chat), {k: [] for k in ("P", "N", "U", "C", "F")})
        n0 = sum(len(x) for x in b["P"])
        if N is not None:
            NN = np.asarray(N, float)
            NN = NN / np.maximum(np.linalg.norm(NN, axis=1, keepdims=True), 1e-9)
            if uv is None:
                uv = np.c_[P[:, 0] + P[:, 2], P[:, 1]] / S
            b["P"].append(W), b["N"].append(NN @ R0.T), b["U"].append(np.asarray(uv, float)), b["C"].append(C)
            b["F"] += [[n0 + i for i in f] for f in F]
            return
        for f in F:
            p = P[f]
            n = dv(np.cross(p[1] - p[0], p[2] - p[0]) + (np.cross(p[2] - p[0], p[3] - p[0]) if len(f) == 4 else 0))
            if uv is not None:
                q = np.asarray(uv, float)[f]
            else:
                v = dv(doc) if doc is not None and abs(n @ dv(doc)) < .9 else np.array([0, 1., 0]) if abs(n[1]) < .8 else np.array([0, 0, -1.])
                u = dv(np.cross(v, n))
                v = np.cross(n, u)
                q = np.c_[p @ u, p @ v] / S
                if chat in ("go", "that-go"):
                    q = q + np.floor(np.abs(p[0].sum()) * 7.3) / 6
            b["P"].append(W[f]), b["N"].append(np.broadcast_to(n @ R0.T, (len(f), 3))), b["U"].append(q), b["C"].append(C[f])
            b["F"].append([n0 + i for i in range(len(f))])
            n0 += len(f)

    # ----- hình cơ bản -----
    def hop(self, chat, x, y, z, w, h, d, c="#ffffff", vat=0, bo="", toi=0.0):
        """Hộp, (x, y, z) là tâm đáy. bo: các mặt bỏ đi trong "+-xyz". toi: chân tối dần (0..1)."""
        a, e, r = w / 2, d / 2, vat
        C = mau(c)
        if r:  # vát bốn cạnh đứng và mặt trên cho bớt sắc
            q = [(-a + r, e), (a - r, e), (a, e - r), (a, -e + r), (a - r, -e), (-a + r, -e), (-a, -e + r), (-a, e - r)]
        else:
            q = [(-a, e), (a, e), (a, -e), (-a, -e)]
        k = len(q)
        tren = [(px * (1 - r / a), pz * (1 - r / e)) for px, pz in q] if r else q
        P = [(x + px, y, z + pz) for px, pz in q] + [(x + px, y + h - r, z + pz) for px, pz in q] + ([(x + px, y + h, z + pz) for px, pz in tren] if r else [])
        huong = {0: "+z", 1: "+x", 2: "-z", 3: "-x"}
        F = [[i, (i + 1) % k, k + (i + 1) % k, k + i] for i in range(k) if r or huong[i] not in bo]
        t = k
        if r:
            F += [[k + i, k + (i + 1) % k, 2 * k + (i + 1) % k, 2 * k + i] for i in range(k)]
            t = 2 * k
        CC = np.array([C * (1 - toi)] * k + [C] * (len(P) - k))
        if "+y" not in bo:
            F += [[t, t + 1, t + 2, t + 3]] if k == 4 else [[t, t + 1, t + 2, t + 3], [t, t + 3, t + 4, t + 7], [t + 4, t + 5, t + 6, t + 7]]
        if "-y" not in bo:
            F += [[3, 2, 1, 0]] if k == 4 else [[3, 2, 1, 0], [7, 4, 3, 0], [7, 6, 5, 4]]
        self.luoi(chat, P, F, CC, doc=[(1, 0, 0), (0, 1, 0), (0, 0, 1)][int(np.argmax([w, h, d]))])

    def ong(self, chat, a, b, r0, r1=None, n=8, c="#ffffff", nap=True, c2=None):
        a, b = np.asarray(a, float), np.asarray(b, float)
        self.duong(chat, [a, b], [r0, r0 if r1 is None else r1], n, c, nap, c2)

    def duong(self, chat, diem, ban, n=8, c="#ffffff", nap=True, c2=None, det=(1, 1)):
        """Ống mềm đi qua các điểm, bán kính từng điểm. det: ép dẹt theo hai trục mặt cắt."""
        D = np.asarray(diem, float)
        ban = np.broadcast_to(ban, len(D))
        huong = np.gradient(D, axis=0)
        u = np.cross(huong[0], [0, 0, 1.] if abs(dv(huong[0])[2]) < .9 else [1., 0, 0])
        P, N, U, C, v = [], [], [], [], 0
        S = CHAT[chat][0] or 1
        g = np.linspace(0, 2 * np.pi, n + 1)
        lap = max(1, round(2 * np.pi * float(np.mean(ban)) / S)) if chat in ("vo-cay", "go", "that-go") else 2 * np.pi * float(np.mean(ban)) / S
        for i, p in enumerate(D):
            t = dv(huong[i])
            u = dv(u - t * (u @ t))
            w = np.cross(t, u)
            v += np.linalg.norm(p - D[i - 1]) if i else 0
            o = np.outer(np.cos(g), u) * det[0] + np.outer(np.sin(g), w) * det[1]
            P.append(p + o * ban[i]), N.append(np.outer(np.cos(g), u) / det[0] + np.outer(np.sin(g), w) / det[1])
            U.append(np.c_[g / (2 * np.pi) * lap, np.full(n + 1, v / S)])
            C.append(np.broadcast_to(mau(c) if c2 is None else mau(c) + (mau(c2) - mau(c)) * i / (len(D) - 1), (n + 1, 3)))
        F = [[i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j + 1, (i + 1) * (n + 1) + j] for i in range(len(D) - 1) for j in range(n)]
        self.luoi(chat, np.vstack(P), F, np.vstack(C), np.vstack(N), np.vstack(U))
        if nap:
            for i, k in ((0, -1), (len(D) - 1, 1)):
                if ban[i] > .004:
                    q = P[i][:-1]
                    self.luoi(chat, np.vstack([q, D[i][None]]), [[n, j, (j + 1) % n][::k] for j in range(n)], C[i][0])

    def tien(self, chat, ho_so, n=16, c="#ffffff", x=0, y=0, z=0, goc=360):
        """Khối tròn xoay, ho_so: [(bán kính, cao)] từ dưới lên."""
        H = np.asarray(ho_so, float)
        g = np.linspace(0, np.radians(goc), n + 1)
        t = np.gradient(H, axis=0)
        S = CHAT[chat][0] or 1
        dai = np.r_[0, np.cumsum(np.linalg.norm(np.diff(H, axis=0), axis=1))]
        P = np.array([[x + r * np.sin(a), y + h, z + r * np.cos(a)] for r, h in H for a in g])
        N = np.array([[q[1] * np.sin(a), -q[0], q[1] * np.cos(a)] for q in t for a in g])
        U = np.array([[a * max(H[:, 0].max(), .05) / S, d / S] for d in dai for a in g])
        F = [[i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j + 1, (i + 1) * (n + 1) + j] for i in range(len(H) - 1) for j in range(n)]
        self.luoi(chat, P, F, c, N, U)

    def cau(self, chat, x, y, z, rx, ry=None, rz=None, n=12, c="#ffffff"):
        ry, rz = ry or rx, rz or rx
        P, N, U = [], [], []
        k = n // 2
        for i in range(k + 1):
            for j in range(n + 1):
                a, b = np.pi * (i / k - .5), 2 * np.pi * j / n
                d = np.array([np.cos(a) * np.sin(b), np.sin(a), np.cos(a) * np.cos(b)])
                P.append(d * [rx, ry, rz] + [x, y, z]), N.append(d / [rx, ry, rz]), U.append((j / n, i / k))
        self.luoi(chat, P, [[i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j + 1, (i + 1) * (n + 1) + j] for i in range(k) for j in range(n)], c, N, U)

    def tam(self, chat, a, b, c3, d, c="#ffffff", hai_mat=False, uv=None):
        self.luoi(chat, [a, b, c3, d], [[0, 1, 2, 3]] + ([[3, 2, 1, 0]] if hai_mat else []), c, uv=uv)

    # ----- phần nhà -----
    def tuong(self, chat, a, b, cao, day=.2, y=0, lo=(), c="#ffffff", ban=.45, cham=True):
        """Tường từ a tới b (x, z), mặt ngoài ở bên phải hướng đi a→b. lo: các lỗ (từ, tới, chân, đỉnh)."""
        a, b = np.asarray(a, float), np.asarray(b, float)
        L = np.linalg.norm(b - a)
        t = (b - a) / L
        n = np.array([-t[1], t[0]])
        us = sorted({0, L, *[v for q in lo for v in q[:2]], *np.arange(1.5, L - .5, 1.5)})
        vs = sorted({0, cao, *[v for q in lo for v in q[2:4]], *[v for v in (.18, .6, cao - .35) if 0 < v < cao]})
        rong = lambda u, v: any(q[0] <= u <= q[1] and q[2] <= v <= q[3] for q in lo)
        C0 = mau(c)

        def d3(u, v, ra):
            q = a + t * u + n * day / 2 * ra
            return (q[0], y + v, q[1])

        be = {(u, v): 1 - ban * (np.exp(-v / .28) * (.8 + .4 * rng.random()) + .35 * max(0, 1 - (cao - v) / .4) * rng.random()) for u in us for v in vs}
        reu = mau("#8f8a70")
        for ra in (1, -1):
            P, C, F, so = [], [], [], {}
            for u in us:
                for v in vs:
                    so[u, v] = len(P)
                    P.append(d3(u, v, ra))
                    k = np.clip(be[u, v], .3, 1)
                    C.append(C0 * k * (reu + (1 - reu) * min(1, k + .25)))
            for i in range(len(us) - 1):
                for j in range(len(vs) - 1):
                    if not rong((us[i] + us[i + 1]) / 2, (vs[j] + vs[j + 1]) / 2):
                        f = [so[us[i], vs[j]], so[us[i + 1], vs[j]], so[us[i + 1], vs[j + 1]], so[us[i], vs[j + 1]]]
                        F.append(f[::ra])
            self.luoi(chat, P, F, C)
        for u0, u1, v0, v1, *_ in lo:  # thành lỗ cửa
            self.tam(chat, d3(u0, v0, -1), d3(u0, v1, -1), d3(u0, v1, 1), d3(u0, v0, 1), C0 * .9, True)
            self.tam(chat, d3(u1, v0, 1), d3(u1, v1, 1), d3(u1, v1, -1), d3(u1, v0, -1), C0 * .9, True)
            self.tam(chat, d3(u0, v1, 1), d3(u0, v1, -1), d3(u1, v1, -1), d3(u1, v1, 1), C0 * .8, True)
            if v0 > 0:
                self.tam(chat, d3(u0, v0, 1), d3(u1, v0, 1), d3(u1, v0, -1), d3(u0, v0, -1), C0, True)
        self.tam(chat, d3(0, cao, 1), d3(0, cao, -1), d3(L, cao, -1), d3(L, cao, 1), C0, True)
        for u, s in ((0, 1), (L, -1)):
            self.tam(chat, d3(u, 0, s), d3(u, 0, -s), d3(u, cao, -s), d3(u, cao, s), C0 * .85, True)
        if cham:
            moc = sorted({0, L, *[v for q in lo if q[2] < .4 for v in q[:2]]})
            for p, q in zip(moc, moc[1:]):
                if not any(k[0] <= (p + q) / 2 <= k[1] and k[2] < .4 for k in lo):
                    self.va(a + t * p, a + t * q, day, y, y + cao)
        self._t = lambda u, v, ra=0: np.array([*(a + t * u + n * ra), 0])[[0, 2, 1]] + [0, y + v, 0]
        return self._t

    def va(self, a, b, day, y0=0, y1=3):
        """Thanh chắn từ a tới b, bề dày `day`, để người chơi không đi xuyên."""
        w = lambda p: (self.R @ np.array([p[0], 0, p[1]]) + self.T)[[0, 2]]
        s = np.cbrt(np.linalg.det(self.R))
        p, q = w(a), w(b)
        self.cham.append([round(float(v), 3) for v in (*p, *q, day * s, y0 * s + self.T[1], y1 * s + self.T[1])])

    def va_hop(self, x, z, w, d, y0=0, y1=1):
        self.va((x - w / 2, z), (x + w / 2, z), d, y0, y1)

    def nen(self, x0, z0, x1, z1, y):
        """Mặt sàn đi lên được, cao y."""
        p, q = self.R @ np.array([x0, y, z0]) + self.T, self.R @ np.array([x1, y, z1]) + self.T
        self.san.append([round(float(v), 3) for v in (min(p[0], q[0]), min(p[2], q[2]), max(p[0], q[0]), max(p[2], q[2]), p[1])])

    # ----- xuất -----
    def mang(self):
        return {k: {q: np.vstack(b[q]) for q in "PNUC"} | {"F": b["F"]} for k, b in self.m.items()}

    def tam_giac(self):
        return sum(len(f) - 2 for b in self.m.values() for f in b["F"])

    def glb(self, sau=3):
        J = {"asset": {"version": "2.0", "generator": "BlenderAI lang-mau"}, "scene": 0, "scenes": [{"nodes": [0]}], "nodes": [{"name": self.ten, "children": [], "extras": {"cham": self.cham, "san": self.san}}],
             "meshes": [], "materials": [], "accessors": [], "bufferViews": [], "textures": [], "images": [], "samplers": [{"magFilter": 9729, "minFilter": 9987}]}
        B, mv = bytearray(), {}

        def gui(a, kieu, loai, dich, chuan=False, mm=False):
            J["bufferViews"].append({"buffer": 0, "byteOffset": len(B), "byteLength": a.nbytes, "target": dich} | ({"byteStride": 4} if chuan else {}))
            q = {"bufferView": len(J["bufferViews"]) - 1, "componentType": kieu, "count": len(a), "type": loai} | ({"normalized": True} if chuan else {})
            if mm:
                q |= {"min": a.min(0).tolist(), "max": a.max(0).tolist()}
            B.extend(a.tobytes()), B.extend(b"\0" * (-len(B) % 4))
            J["accessors"].append(q)
            return len(J["accessors"]) - 1

        def vl(chat):
            if chat not in mv:
                S, nham, kim = CHAT[chat]
                p = {"roughnessFactor": nham, "metallicFactor": kim}
                m = {"name": chat, "pbrMetallicRoughness": p}
                if S or chat in LA:
                    def anh(d):
                        J["images"].append({"uri": "../" * sau + f"chat-lieu/{chat}-{d}", "name": f"{chat}-{d}"[:-4]})
                        J["textures"].append({"source": len(J["images"]) - 1, "sampler": 0})
                        return {"index": len(J["textures"]) - 1}
                    if chat in LA:
                        p["baseColorTexture"] = anh("mau.png")
                        m |= {"alphaMode": "MASK", "alphaCutoff": .4, "doubleSided": True}
                    else:
                        p["baseColorTexture"], m["normalTexture"], p["metallicRoughnessTexture"] = anh("mau.jpg"), anh("noi.jpg"), anh("nham.jpg")
                        m["occlusionTexture"] = dict(p["metallicRoughnessTexture"])
                if chat == "den":
                    m["emissiveFactor"] = [1, .8, .5]
                J["materials"].append(m)
                mv[chat] = len(J["materials"]) - 1
            return mv[chat]

        for nut in sorted({k[0] for k in self.m}):
            tam_ = self.cac_nut.get(nut, np.zeros(3))
            ps = []
            for (n, chat), b in self.mang().items():
                if n != nut:
                    continue
                F = np.array([t for f in b["F"] for t in ([f[0], f[i], f[i + 1]] for i in range(1, len(f) - 1))], "u4").ravel()
                U = b["U"] if chat in LA else b["U"] * [1, -1] + [0, chat == "bien"]
                C = np.c_[np.clip(b["C"], 0, 1) * 255 + .5, np.full(len(b["C"]), 255)].astype("u1")
                ps.append({"attributes": {"POSITION": gui((b["P"] - tam_).astype("f4"), 5126, "VEC3", 34962, mm=True), "NORMAL": gui(b["N"].astype("f4"), 5126, "VEC3", 34962),
                                          "TEXCOORD_0": gui(U.astype("f4"), 5126, "VEC2", 34962), "COLOR_0": gui(C, 5121, "VEC4", 34962, True)},
                           "indices": gui(F.astype("u2") if len(b["P"]) < 65535 else F, 5123 if len(b["P"]) < 65535 else 5125, "SCALAR", 34963), "material": vl(chat)})
            J["meshes"].append({"name": nut or self.ten, "primitives": ps})
            if nut:
                J["nodes"].append({"name": nut, "mesh": len(J["meshes"]) - 1, "translation": [float(v) for v in tam_]})
                J["nodes"][0]["children"].append(len(J["nodes"]) - 1)
            else:
                J["nodes"][0]["mesh"] = len(J["meshes"]) - 1
        if not J["nodes"][0]["children"]:
            del J["nodes"][0]["children"]
        if not J["images"]:
            for k in ("textures", "images", "samplers"):
                del J[k]
        J["buffers"] = [{"byteLength": len(B)}]
        h = json.dumps(J, ensure_ascii=False, separators=(",", ":")).encode()
        h += b" " * (-len(h) % 4)
        return struct.pack("<4sII", b"glTF", 2, 28 + len(h) + len(B)) + struct.pack("<I4s", len(h), b"JSON") + h + struct.pack("<I4s", len(B), b"BIN\0") + bytes(B)

    def blend(self, f):
        """Lưu .blend, đỉnh trùng được hàn lại, ảnh trỏ tương đối tới chat-lieu/."""
        import bpy
        bpy.ops.wm.read_factory_settings(use_empty=True)
        doi = lambda p: np.c_[p[:, 0], -p[:, 2], p[:, 1]]
        goc = None
        for nut in sorted({k[0] for k in self.m}):
            tam_ = self.cac_nut.get(nut, np.zeros(3))
            P, N, U, C, F, M, chats, n0 = [], [], [], [], [], [], [], 0
            for (n, chat), b in self.mang().items():
                if n != nut:
                    continue
                P.append(b["P"] - tam_), N.append(b["N"]), U.append(b["U"] if chat not in LA else b["U"] * [1, -1] + [0, 1]), C.append(b["C"])
                F += [[i + n0 for i in q] for q in b["F"]]
                M += [len(chats)] * len(b["F"])
                chats.append(chat)
                n0 += len(b["P"])
            P, N, U, C = doi(np.vstack(P)), doi(np.vstack(N)), np.vstack(U), np.vstack(C)
            _, dau, ve = np.unique(P.round(4), axis=0, return_index=True, return_inverse=True)
            ve = ve.ravel()
            giu = [i for i, q in enumerate(F) if len({int(ve[v]) for v in q}) == len(q)]
            F, M = [F[i] for i in giu], [M[i] for i in giu]
            me = bpy.data.meshes.new(nut or self.ten)
            me.from_pydata(P[dau].tolist(), [], [[int(ve[v]) for v in q] for q in F])
            goc_ = np.array([v for q in F for v in q])
            if len(me.loops) == len(goc_):
                me.uv_layers.new(name="UVMap").data.foreach_set("uv", U[goc_].ravel())
                a = me.color_attributes.new("Mau", "BYTE_COLOR", "CORNER")
                a.data.foreach_set("color", np.c_[C[goc_], np.ones(len(goc_))].ravel())
                me.polygons.foreach_set("material_index", M)
                me.polygons.foreach_set("use_smooth", [True] * len(F))
                me.normals_split_custom_set(N[goc_].tolist())
            for chat in chats:
                me.materials.append(self._vat_lieu(bpy, chat, f))
            o = bpy.data.objects.new(nut or self.ten, me)
            o.location = (tam_[0], -tam_[2], tam_[1])
            bpy.context.scene.collection.objects.link(o)
            if not nut:
                goc = o
            elif goc:
                o.parent = goc
        f.parent.mkdir(parents=True, exist_ok=True)
        bpy.context.preferences.filepaths.save_version = 0
        bpy.ops.wm.save_as_mainfile(filepath=str(f), compress=True, relative_remap=False)

    @staticmethod
    def _vat_lieu(bpy, chat, f):
        if chat in bpy.data.materials:
            return bpy.data.materials[chat]
        S, nham, kim = CHAT[chat]
        m = bpy.data.materials.new(chat)
        m.use_nodes = True
        t = m.node_tree
        p = next(n for n in t.nodes if n.type == "BSDF_PRINCIPLED")
        p.inputs["Roughness"].default_value, p.inputs["Metallic"].default_value = nham, kim
        mc = t.nodes.new("ShaderNodeVertexColor")
        mc.layer_name = "Mau"
        mix = t.nodes.new("ShaderNodeMix")
        mix.data_type, mix.blend_type = "RGBA", "MULTIPLY"
        mix.inputs[0].default_value = 1
        t.links.new(mc.outputs["Color"], mix.inputs[6])
        t.links.new(mix.outputs[2], p.inputs["Base Color"])
        mix.inputs[7].default_value = (1, 1, 1, 1)
        sau = "//" + "../" * len(f.parent.relative_to(kho.GOC).parts) + "chat-lieu/"

        def anh(d, mau_=False):
            n = t.nodes.new("ShaderNodeTexImage")
            n.image = bpy.data.images.load(str(kho.GOC / "chat-lieu" / f"{chat}-{d}"), check_existing=True)
            n.image.filepath = sau + f"{chat}-{d}"
            if not mau_:
                n.image.colorspace_settings.name = "Non-Color"
            return n
        if chat in LA:
            a = anh("mau.png", True)
            t.links.new(a.outputs["Color"], mix.inputs[7]), t.links.new(a.outputs["Alpha"], p.inputs["Alpha"])
        elif S:
            t.links.new(anh("mau.jpg", True).outputs["Color"], mix.inputs[7])
            tach, noi = t.nodes.new("ShaderNodeSeparateColor"), t.nodes.new("ShaderNodeNormalMap")
            t.links.new(anh("nham.jpg").outputs["Color"], tach.inputs[0])
            t.links.new(tach.outputs[1], p.inputs["Roughness"]), t.links.new(tach.outputs[2], p.inputs["Metallic"])
            t.links.new(anh("noi.jpg").outputs["Color"], noi.inputs["Color"]), t.links.new(noi.outputs[0], p.inputs["Normal"])
        return m
