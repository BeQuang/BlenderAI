"""Đồ nghề chung để dựng mô hình cho game Làng Mùa Hội.

Mọi toạ độ viết theo hệ của game: x sang đông, y lên trời, z ra phía mặt tiền.
Hàm `_bl` đổi sang hệ của Blender ở một chỗ duy nhất.
Mỗi mặt có một "ô màu": ô `goc` giữ nguyên màu, các ô khác (tuong, mai, ao, quan...) để trắng
rồi game nhân màu vào, nhờ vậy một mô hình dùng được cho nhiều nhà, nhiều bộ áo.
"""
import math
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import kho  # noqa: E402

TAU = 2 * math.pi
rng = np.random.default_rng(7)


def mau(h):
    """Mã hex sang màu tuyến tính."""
    if not isinstance(h, str):
        return np.asarray(h, float)
    h = h.lstrip("#")
    c = np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def tron(a, b, t):
    t = np.clip(np.asarray(t, float), 0, 1)[..., None]
    return mau(a) * (1 - t) + mau(b) * t


def xoay(rx=0, ry=0, rz=0):
    """Ma trận xoay thứ tự YXZ, giống Builder của game."""
    cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    X = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Y = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Z = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return Y @ X @ Z


class Khoi:
    """Gom nhiều hình nhỏ thành một mô hình."""

    def __init__(self, ten):
        self.ten, self.V, self.C, self.N, self.F, self.O, self.W, self.n = ten, [], [], [], [], [], [], 0
        self.R, self.T, self.S = np.eye(3), np.zeros(3), 1.0
        self.o_mau, self.xuong = "goc", None

    # ----- khung toạ độ và ô màu -----
    @contextmanager
    def tai(self, x=0, y=0, z=0, ry=0, s=1, rx=0, rz=0):
        old = self.R, self.T, self.S
        self.T = self.T + self.R @ (np.array([x, y, z], float) * self.S)
        self.R, self.S = self.R @ xoay(rx, ry, rz), self.S * s
        yield self
        self.R, self.T, self.S = old

    @contextmanager
    def o(self, ten):
        old, self.o_mau = self.o_mau, ten
        yield self
        self.o_mau = old

    @contextmanager
    def theo(self, xuong):
        """Gắn các hình bên trong vào xương: tên xương, hoặc hàm (V) -> {xương: trọng số}."""
        old, self.xuong = self.xuong, xuong
        yield self
        self.xuong = old

    def them(self, V, F, c="#ffffff", phap=None, lech=0.0):
        """phap: pháp tuyến tự đặt (lá, cỏ). lech: màu lệch ngẫu nhiên từng khối cho bớt đều."""
        V = np.asarray(V, float)
        goc = V
        V = (self.R @ (V * self.S).T).T + self.T
        C = np.broadcast_to(mau(c), V.shape).copy()
        if lech:
            C *= 1 + rng.uniform(-lech, lech)
        self.V.append(V)
        self.C.append(C)
        self.N.append(np.full(V.shape, np.nan) if phap is None else (self.R @ np.asarray(phap, float).T).T)
        for f in F:
            self.F.append([int(i) + self.n for i in f])
            self.O.append(self.o_mau)
        w = self.xuong(V) if callable(self.xuong) else {self.xuong: np.ones(len(V))} if self.xuong else {}
        self.W.append((self.n, len(V), w))
        self.n += len(V)
        del goc
        return self

    # ----- hình cơ bản -----
    def hop(self, c, x, y, z, w, h, d, rx=0, ry=0, rz=0, vat=None, chia=None, lech=0.0):
        """Hộp vát cạnh. `chia` là cỡ ô lưới lớn nhất, để bóng đổ mềm trên mảng tường rộng."""
        H = np.array([w, h, d], float) / 2
        b = min(.035, H.min() * .45) if vat is None else min(vat, H.min() * .9)
        V, F = [], []

        def luoi(ax, s):
            u, v = [(1, 2), (2, 0), (0, 1)][ax]
            nu, nv = [max(1, int(np.ceil(2 * H[k] / chia))) if chia else 1 for k in (u, v)]
            o = len(V)
            for i in range(nu + 1):
                for j in range(nv + 1):
                    p = np.zeros(3)
                    p[ax], p[u], p[v] = s * H[ax], (H[u] - b) * (2 * i / nu - 1), (H[v] - b) * (2 * j / nv - 1)
                    V.append(p)
            for i in range(nu):
                for j in range(nv):
                    q = [o + i * (nv + 1) + j, o + (i + 1) * (nv + 1) + j, o + (i + 1) * (nv + 1) + j + 1, o + i * (nv + 1) + j + 1]
                    F.append(q if s > 0 else q[::-1])
            return lambda a, c2: o + (nu if a > 0 else 0) * (nv + 1) + (nv if c2 > 0 else 0)

        g = {(ax, s): luoi(ax, s) for ax in range(3) for s in (1, -1)}

        def dinh(ax, s):  # góc của mặt ax theo dấu s=(sx,sy,sz)
            u, v = [(1, 2), (2, 0), (0, 1)][ax]
            return g[ax, s[ax]](s[u], s[v])

        def chieu(f):
            p = [np.array(V[i]) for i in f]
            n = np.cross(p[1] - p[0], p[2] - p[0])
            return f if n @ (sum(p) / len(p)) > 0 else f[::-1]
        for ax in range(3):  # 12 cạnh vát
            u, v = [(1, 2), (2, 0), (0, 1)][ax]
            for su in (1, -1):
                for sv in (1, -1):
                    a, c2 = [0, 0, 0], [0, 0, 0]
                    a[ax], a[u], a[v] = 1, su, sv
                    c2[ax], c2[u], c2[v] = -1, su, sv
                    F.append(chieu([dinh(u, a), dinh(u, c2), dinh(v, c2), dinh(v, a)]))
        for s in np.ndindex(2, 2, 2):
            k = [1 - 2 * i for i in s]
            F.append(chieu([dinh(0, k), dinh(1, k), dinh(2, k)]))
        V = (xoay(rx, ry, rz) @ np.array(V).T).T + (x, y, z)
        return self.them(V, F, c, lech=lech)

    def tien(self, c, vong, canh=12, dau=True, tam=(0, 0), nep=0, so_nep=0, cung=None, lech=0.0):
        """Tiện tròn theo trục đứng. vong: [(y, rx, rz)] hoặc [(y, r)] từ dưới lên, thêm (.., dx, dz) để uốn.
        nep, so_nep: độ sâu và số nếp gấp vải (nhân với hệ số dưới nhiều trên ít). cung: (góc đầu, góc cuối)."""
        vong = [(v[0], v[1], v[1], 0, 0) if len(v) == 2 else (*v, 0, 0) if len(v) == 3 else v for v in vong]
        m = len(vong)
        kin = cung is None
        a = np.linspace(0, TAU, canh, endpoint=False) if kin else np.linspace(*cung, canh)
        V = []
        for i, (y, rx, rz, dx, dz) in enumerate(vong):
            k = 1 + nep * (1 - i / max(1, m - 1)) ** 1.5 * np.cos(a * so_nep)
            V.append(np.stack([np.sin(a) * rx * k + dx + tam[0], np.full(canh, y), np.cos(a) * rz * k + dz + tam[1]], 1))
        V = np.concatenate(V)
        F = []
        for i in range(m - 1):
            for j in range(canh if kin else canh - 1):
                k = (j + 1) % canh
                F.append([i * canh + j, i * canh + k, (i + 1) * canh + k, (i + 1) * canh + j])
        if dau and kin:
            F += [list(range(canh))[::-1], list(range((m - 1) * canh, m * canh))]
        if not isinstance(c, str) and np.ndim(c) == 2:
            c = np.repeat(c, canh, 0)
        return self.them(V, F, c, lech=lech)

    def tru(self, c, x, y, z, tren, duoi, h, canh=12, lech=0.0):
        """Trụ tròn, tâm ở (x, y, z), mép vát nhẹ."""
        b = min(.03, h * .2, tren * .3 + .001)
        return self.tien(c, [(y - h / 2, duoi * .97 - b * .5), (y - h / 2 + b, duoi), (y + h / 2 - b, tren), (y + h / 2, tren * .97 - b * .5)], canh, tam=(x, z), lech=lech)

    def cau(self, c, x, y, z, rx, ry=None, rz=None, muc=2, xoay_=None, lech=0.0):
        P, F = _cau(muc)
        V = P * (rx, rx if ry is None else ry, rx if rz is None else rz)
        if xoay_:
            V = (xoay(*xoay_) @ V.T).T
        return self.them(V + (x, y, z), F, c, lech=lech)

    def ong(self, c, diem, r, canh=8, c2=None, det=1.0, lech=0.0):
        """Ống uốn theo đường điểm; r là số hoặc danh sách; det < 1 là ống dẹt."""
        P = np.array(diem, float)
        n = len(P)
        r = np.broadcast_to(np.asarray(r, float), (n,))
        t = np.gradient(P, axis=0)
        t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-9
        e = np.cross(t[0], (0, 1.0, 0) if abs(t[0][1]) < .9 else (1.0, 0, 0))
        V, T = [], []
        a = np.linspace(0, TAU, canh, endpoint=False)
        for i in range(n):
            e = e - t[i] * (e @ t[i])
            e /= np.linalg.norm(e)
            f = np.cross(t[i], e)
            V.append(P[i] + r[i] * (np.outer(np.cos(a), e) + det * np.outer(np.sin(a), f)))
            T += [i / max(1, n - 1)] * canh
        F = [[i * canh + j, i * canh + (j + 1) % canh, (i + 1) * canh + (j + 1) % canh, (i + 1) * canh + j] for i in range(n - 1) for j in range(canh)]
        F += [list(range(canh))[::-1], list(range((n - 1) * canh, n * canh))]
        return self.them(np.concatenate(V), F, c if c2 is None else tron(c, c2, np.array(T)), lech=lech)

    def vanh(self, c, x, y, z, R, r, rx=0, ry=0, rz=0, canh=18, ngang=6):
        """Vành tròn (bánh xe, vòng tre), mặc định nằm ngang."""
        a, b = np.meshgrid(np.linspace(0, TAU, canh, endpoint=False), np.linspace(0, TAU, ngang, endpoint=False), indexing="ij")
        V = np.stack([(R + r * np.cos(b)) * np.sin(a), r * np.sin(b), (R + r * np.cos(b)) * np.cos(a)], -1).reshape(-1, 3)
        F = [[i * ngang + j, ((i + 1) % canh) * ngang + j, ((i + 1) % canh) * ngang + (j + 1) % ngang, i * ngang + (j + 1) % ngang] for i in range(canh) for j in range(ngang)]
        return self.them((xoay(rx, ry, rz) @ V.T).T + (x, y, z), F, c)

    def la(self, c, goc, huong, dai, rong, c2=None, cong=.3, len_=(0, 1, 0), dot=4, phap=None):
        """Một chiếc lá thuôn, cong xuống. `phap`: pháp tuyến chung, bỏ trống thì hướng lên."""
        g, h, u = np.array(goc, float), np.array(huong, float), np.array(len_, float)
        h /= np.linalg.norm(h)
        ngang = np.cross(h, u)
        ngang /= np.linalg.norm(ngang) + 1e-9
        up = np.cross(ngang, h)
        V, T = [], []
        for i in range(dot + 1):
            t = i / dot
            p = g + h * dai * t - np.array([0, 1, 0]) * cong * dai * t * t
            w = rong * math.sin(math.pi * min(.96, .12 + t * .86)) ** .8
            for s in ((-1, 1) if i < dot else (0,)):
                V.append(p + ngang * w * s * .5 + up * abs(s) * w * .12)
                T.append(t)
        F = [[2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2] for i in range(dot - 1)] + [[2 * dot - 2, 2 * dot - 1, 2 * dot]]
        nn = np.broadcast_to(np.array(phap if phap is not None else up, float), (len(V), 3))
        return self.them(V, F, c if c2 is None else tron(c, c2, np.array(T)), nn)

    def nan(self, khoi, luoi=.02, muot=8, giu=.3, canh_mau=.03):
        """Nặn: hoà các bầu dục [(tâm, bán kính, xoay z, màu)] vào nhau như đất sét (Remesh của Blender)."""
        o = []
        for (c, r, g, _) in khoi:
            P, F = _cau(3)
            V = (xoay(0, 0, g) @ (P * r).T).T + c
            o.append((V, F))
        me = bpy.data.meshes.new("nan")
        v = np.concatenate([a for a, _ in o])
        k = np.cumsum([0] + [len(a) for a, _ in o])
        me.from_pydata(v.tolist(), [], [[i + k[n] for i in f] for n, (_, F) in enumerate(o) for f in F])
        ob = bpy.data.objects.new("nan", me)
        bpy.context.scene.collection.objects.link(ob)
        m = ob.modifiers.new("a", "REMESH"); m.mode, m.voxel_size = "VOXEL", luoi
        m = ob.modifiers.new("b", "SMOOTH"); m.factor, m.iterations = .5, muot
        if giu < 1:
            m = ob.modifiers.new("c", "DECIMATE"); m.ratio = giu
        kq = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
        V = np.array([p.co for p in kq.vertices])
        F = [list(p.vertices) for p in kq.polygons]
        bpy.data.objects.remove(ob)
        D = []
        for c, r, g, _ in khoi:
            d = (xoay(0, 0, -g) @ (V - c).T).T
            D.append((np.linalg.norm(d / np.array(r), axis=1) - 1) * min(r))
        D = np.stack(D, 1)
        w = np.exp(-(D - D.min(1, keepdims=True)) / canh_mau)
        w /= w.sum(1, keepdims=True)
        return self.them(V, F, w @ np.stack([mau(q[3]) for q in khoi]))

    # ----- hoàn thiện -----
    def xong(self, ao=1.2, dam=.75, dat=True, goc_nhon=38, tia=24, sang=.10):
        """Tính bóng khe (ambient occlusion) vào màu đỉnh rồi tạo object trong Blender."""
        V, C, N0 = np.concatenate(self.V), np.concatenate(self.C), np.concatenate(self.N)
        F, O = self.F, np.array(self.O)
        me = bpy.data.meshes.new(self.ten)
        B = np.stack([V[:, 0], -V[:, 2], V[:, 1]], 1)
        me.from_pydata(B.tolist(), [], F)
        me.validate(clean_customdata=False)
        assert len(me.polygons) == len(F), (self.ten, len(me.polygons), len(F))
        tay = ~np.isnan(N0[:, 0])
        n = np.empty(len(V) * 3)
        me.vertices.foreach_get("normal", n)
        n = n.reshape(-1, 3)
        nb = np.stack([N0[:, 0], -N0[:, 2], N0[:, 1]], 1)
        n[tay] = nb[tay] / (np.linalg.norm(nb[tay], axis=1, keepdims=True) + 1e-9)
        if dam:
            f2 = F + ([[len(V), len(V) + 1, len(V) + 2, len(V) + 3]] if dat else [])
            b2 = B.tolist() + [[-60, -60, B[:, 2].min() - .001], [60, -60, B[:, 2].min() - .001], [60, 60, B[:, 2].min() - .001], [-60, 60, B[:, 2].min() - .001]]
            cay = BVHTree.FromPolygons(b2, f2)
            k = np.arange(tia) + .5
            ph, r = k * 2.39996, np.sqrt(k / tia)
            H = np.stack([np.cos(ph) * r, np.sin(ph) * r, np.sqrt(1 - r * r)], 1)
            t = np.cross(n, np.where(np.abs(n[:, 2:]) < .9, [[0, 0, 1.0]], [[1.0, 0, 0]]))
            t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-9
            b = np.cross(n, t)
            che = np.zeros(len(V))
            P = B + n * .006
            for i in range(len(V)):
                D = H[:, :1] * t[i] + H[:, 1:2] * b[i] + H[:, 2:] * n[i]
                p, s = Vector(P[i]), 0
                for d in D:
                    q = cay.ray_cast(p, Vector(d), ao)[3]
                    if q is not None:
                        s += 1 - q / ao
                che[i] = s / tia
            am = np.clip(1 - dam * che * 1.35, .28, 1)
            # vùng tối ngả ấm, mặt trên hứng sáng: cùng kiểu tô với nghê con
            am = am * (1 - sang + sang * (n[:, 2] + 1))
            C = C * np.stack([am ** .82, am, am ** 1.12], 1)
        a = me.color_attributes.new("Mau", "BYTE_COLOR", "POINT")
        a.data.foreach_set("color", np.concatenate([np.clip(C, 0, 1), np.ones((len(C), 1))], 1).astype("f4").ravel())
        me.color_attributes.active_color_name = "Mau"
        ds = sorted(set(O), key=lambda s: (s != "goc", s))
        for s in ds:
            me.materials.append(vat_lieu(s))
        me.polygons.foreach_set("material_index", [ds.index(s) for s in O])
        me.polygons.foreach_set("use_smooth", [True] * len(F))
        me.set_sharp_from_angle(angle=math.radians(goc_nhon))
        ob = bpy.data.objects.new(self.ten, me)
        bpy.context.scene.collection.objects.link(ob)
        if tay.any():
            me.normals_split_custom_set_from_vertices([tuple(v) for v in n])
        else:
            m = ob.modifiers.new("Phap tuyen", "WEIGHTED_NORMAL")
            m.keep_sharp, m.weight = True, 60
        for bat, dai, w in self.W:
            for b, gt in w.items():
                g = ob.vertex_groups.get(b) or ob.vertex_groups.new(name=b)
                for i in np.nonzero(gt > .01)[0]:
                    g.add([int(bat + i)], float(gt[i]), "REPLACE")
        print(f"  {self.ten}: {sum(len(f) - 2 for f in F)} tam giác, {len(V)} đỉnh", flush=True)
        return ob


_kho = {}


def _cau(muc):
    if muc not in _kho:
        import bmesh
        b = bmesh.new()
        bmesh.ops.create_icosphere(b, subdivisions=muc, radius=1)
        _kho[muc] = np.array([v.co for v in b.verts]), [[v.index for v in f.verts] for f in b.faces]
        b.free()
    return _kho[muc]


def vat_lieu(ten):
    v = bpy.data.materials.get(ten)
    if v:
        return v
    v = bpy.data.materials.new(ten)
    v.use_nodes = True
    n = v.node_tree.nodes
    s = next(x for x in n if x.type == "BSDF_PRINCIPLED")
    a = n.new("ShaderNodeVertexColor")
    a.layer_name = "Mau"
    v.node_tree.links.new(a.outputs["Color"], s.inputs["Base Color"])
    s.inputs["Roughness"].default_value = .75
    return v


def don_canh():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def xuat(ten, cach=0.0, blend=True):
    """Xuất từng mô hình trong cảnh thành file riêng, vào đúng loại ghi ở danh-muc.json. `ten` là tên bộ.

    Bộ có xương (nhan-vat) giữ chung một file. `cach`: xếp hàng các mô hình cho dễ xem khi mở cảnh trong Blender.
    """
    x = 0
    vat = [o for o in bpy.context.scene.objects if not o.parent]
    co_xuong = any(o.type == "ARMATURE" for o in vat)
    for o in bpy.context.scene.objects:
        if o.type == "MESH" and cach:
            r = max(o.dimensions.x, .3) * cach
            o.location.x = x + r / 2
            x += r
    with tempfile.TemporaryDirectory() as tam:
        f = Path(tam) / "bo.glb"
        bpy.ops.export_scene.gltf(filepath=str(f), export_format="GLB", export_apply=True, export_animations=False,
                                  export_vertex_color="ACTIVE", export_all_vertex_colors=False, export_texcoords=False)
        manh = {ten: f.read_bytes()} if co_xuong else kho.tach_glb(f.read_bytes())
    cho_luu = {t: kho.duong(ten, t) for t in manh}
    for t, d in manh.items():
        kho.ghi_file(kho.MO_HINH / f"{cho_luu[t]}.glb", d)
    if blend and co_xuong:
        f = kho.BLEND / f"{cho_luu[ten]}.blend"
        f.parent.mkdir(parents=True, exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=str(f), compress=True)
    elif blend:
        kho.tach_blend(cho_luu)
    print("XONG", ten, len(manh), "mô hình,", sum(map(len, manh.values())) // 1024, "KB")


def mai_ngoi(k, w, d, h, ridge, y, up=0.0, cot=.3, hang=9, c1="#ffffff", o="mai", vong=1.35, day=.13, dau_dao=0.0, bo=None):
    """Mái bốn mặt lợp ngói ống: gờ ngói thật, dốc võng, góc vểnh. Bờ nóc và bờ dải tô màu `bo`."""
    X, Z, R = w / 2, d / 2, ridge / 2

    def diem(mat, u, t):  # u: -1..1 dọc mép, t: 0 mép dưới .. 1 nóc
        cao = h * t ** vong + up * np.abs(u) ** 5 * (1 - t) ** 2.2
        toe = up * .35 * np.abs(u) ** 6 * (1 - t) ** 2
        if mat in (0, 2):
            s = 1 if mat == 0 else -1
            return np.stack([s * (u * (X * (1 - t) + R * t) + np.sign(u) * toe), y + cao, s * (Z * (1 - t) + toe)], -1)
        s = 1 if mat == 1 else -1
        return np.stack([s * (X * (1 - t) + R * t + toe), y + cao, -s * (u * Z * (1 - t) + np.sign(u) * toe)], -1)
    with k.o(o):
        for mat in range(4):
            dai = w if mat in (0, 2) else d
            n = max(3, round(dai / cot))
            us = np.concatenate([[(i + f) / n for f in (0, .28, .5, .72)] for i in range(n)] + [[1.0]]) * 2 - 1
            go = np.concatenate([[0, .7, 1, .7]] * n + [[0]])
            ts = np.linspace(0, 1, hang + 1)
            V, C = [], []
            for i, t in enumerate(ts):
                for b in ((0, 1) if 0 < i < hang else (0,)):
                    P = diem(mat, us, np.full(len(us), t))
                    P[:, 1] += go * .075 * (1 - t * .3) + (.045 if (b or i == 0) else 0)
                    V.append(P)
                    C.append(np.outer(.74 + .30 * go, mau(c1)) * (1 + .05 * np.sin(us * 40 + i * 2.1))[:, None])
            m, L = len(V), len(us)
            F = [[a * L + j, a * L + j + 1, (a + 1) * L + j + 1, (a + 1) * L + j] for a in range(m - 1) for j in range(L - 1)]
            k.them(np.concatenate(V), F, np.concatenate(C))
            # mép mái dày
            P = diem(mat, us[::2], np.zeros(len(us[::2])))
            Q = np.concatenate([P + (0, .045, 0), P - (0, day, 0)])
            L = len(P)
            k.them(Q, [[j + L, j + L + 1, j + 1, j] for j in range(L - 1)], mau(c1) * .5)
        # mặt dưới mái, võng theo đúng dốc mái
        for mat in range(4):
            us = np.linspace(-1, 1, 11)
            V = np.concatenate([diem(mat, us, np.full(11, t)) - (0, day, 0) for t in (0, .15, .35, .6)])
            k.them(V, [[(a + 1) * 11 + j, (a + 1) * 11 + j + 1, a * 11 + j + 1, a * 11 + j] for a in range(3) for j in range(10)], np.full(3, .42))
        bo = np.full(3, .62) if bo is None else mau(bo)
        # bờ dải theo bốn góc
        t = np.linspace(0, 1, 9)
        for sx in (1, -1):
            for sz in (1, -1):
                P = diem(0 if sz > 0 else 2, np.full(9, float(sx * sz)), t) + (0, .07, 0)
                if dau_dao:
                    n = P[0] - P[1]
                    n = n / np.linalg.norm(n)
                    a = np.linspace(0, 1, 7)[1:, None]
                    duoi = P[0] + n * dau_dao * a * (1 - a * .35) + np.array([0, 1, 0]) * dau_dao * 1.0 * a ** 2
                    P = np.concatenate([duoi[::-1], P])
                r = np.full(len(P), .13)
                if dau_dao:
                    r[:6] = np.linspace(.03, .12, 6)
                k.ong(bo, P, r, 7)
        k.hop(bo, 0, y + h + .07, 0, ridge + .3, .3, .3, vat=.08)
    return y + h
