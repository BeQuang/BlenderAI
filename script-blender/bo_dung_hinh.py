"""Bộ đồ nghề dựng nhân vật: khối hoà, ống, vải, bộ xương, động tác, xuất file.

File này không tự chạy. Các script như  tao_dan_lang_que.py  gọi nó.
Quy ước: đơn vị mét, mặt nhân vật hướng về -Y, đuôi T là bên trái, P là bên phải của nhân vật.
"""
import math
import os
import sys
from pathlib import Path

import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kho  # noqa: E402

sin, cos, pi, tau = math.sin, math.cos, math.pi, 2 * math.pi
HAI_BEN = ((1, "T"), (-1, "P"))


def ma_mau(h):
    """Mã màu hex sang giá trị tuyến tính mà Blender dùng."""
    h = h.lstrip("#")
    c = np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)])
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def muot(a, b, t):
    t = min(1, max(0, (t - a) / (b - a)))
    return t * t * (3 - 2 * t)


def cong(diem, n=16):
    """Đường cong mềm đi qua các điểm (Catmull-Rom)."""
    p = [np.array(d, float) for d in diem]
    p = [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]
    ra = []
    for u in np.linspace(0, len(p) - 3, n):
        i = min(int(u), len(p) - 4)
        t, (a, b, c, d) = u - i, p[i:i + 4]
        ra.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return ra


# ===== HAI LOẠI KHỐI ĐỂ HOÀ VÀO NHAU =====
class Bau:
    """Khối bầu dục."""

    def __init__(self, tam, r, xuong, mau, xoay=(0, 0, 0)):
        self.tam, self.r, self.xuong, self.mau = np.array(tam, float), np.array(r, float), xuong, mau
        self.xoay = np.array(Euler(xoay).to_matrix())

    def luoi(self):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=1)
        o = bpy.context.object
        o.data.transform(Matrix.Translation(self.tam) @ Matrix(self.xoay).to_4x4() @ Matrix.Diagonal((*self.r, 1)))
        return [o]

    def xa(self, P):
        k = np.linalg.norm((P - self.tam) @ self.xoay / self.r, axis=1)
        return (k - 1) * self.r.min()


class Que:
    """Khối que đầu tròn, to nhỏ từ a sang b."""

    def __init__(self, a, b, ra, rb, xuong, mau):
        self.a, self.b, self.ra, self.rb = np.array(a, float), np.array(b, float), ra, rb
        self.xuong, self.mau = xuong, mau

    def luoi(self):
        n = max(3, int(np.linalg.norm(self.b - self.a) / min(self.ra, self.rb) * 3) + 1)
        return [Bau(self.a + (self.b - self.a) * t, [self.ra + (self.rb - self.ra) * t] * 3, "", "").luoi()[0]
                for t in np.linspace(0, 1, n)]

    def xa(self, P):
        d = self.b - self.a
        t = np.clip((P - self.a) @ d / (d @ d), 0, 1)
        return np.linalg.norm(P - self.a - t[:, None] * d, axis=1) - (self.ra + (self.rb - self.ra) * t)


def gop(ds):
    bpy.ops.object.select_all(action="DESELECT")
    for o in ds:
        o.select_set(True)
    bpy.context.view_layer.objects.active = ds[0]
    if len(ds) > 1:
        bpy.ops.object.join()
    return bpy.context.object


def don_canh():
    if bpy.context.object and bpy.context.object.mode != "OBJECT":
        bpy.ops.object.mode_set(mode="OBJECT")
    for khoi in (bpy.data.objects, bpy.data.meshes, bpy.data.armatures, bpy.data.materials,
                 bpy.data.actions, bpy.data.lights, bpy.data.cameras):
        for x in list(khoi):
            khoi.remove(x)


# ===== TƯ THẾ =====
class Dang:
    """Một tư thế. Góc quay tính theo trục thế giới: x gật, y nghiêng, z xoay."""

    def __init__(self, nv):
        self.nv, self.q, self.d, self.g = nv, {}, {}, {}

    def xoay(self, b, x=0, y=0, z=0):
        self.q[b] = Matrix.Rotation(z, 3, "Z") @ Matrix.Rotation(y, 3, "Y") @ Matrix.Rotation(x, 3, "X")

    def doi(self, b, x=0, y=0, z=0):
        self.d[b] = Vector((x, y, z))

    def gian(self, b, ngang, cao):
        self.g[b] = (ngang, cao)

    def bien(self, b):
        """Phép biến đổi của xương b so với tư thế gốc, tính trong toạ độ nhân vật."""
        if b is None:
            return Matrix()
        dau, _, cha = self.nv.xuong[b]
        dau, r = Vector(dau), self.nv.nghi[b]
        ng, ca = self.g.get(b, (1, 1))
        s = r @ Matrix.Diagonal((ng, ca, ng)) @ r.inverted()
        m = (self.q.get(b, Matrix.Identity(3)) @ s).to_4x4()
        return self.bien(cha) @ Matrix.Translation(dau + self.d.get(b, Vector())) @ m @ Matrix.Translation(-dau)

    def dat(self, b, m):
        """Đặt xương b vào đúng phép biến đổi m."""
        dau, _, cha = self.nv.xuong[b]
        dau, t = Vector(dau), self.bien(cha).inverted() @ m
        self.q[b] = t.to_quaternion().to_matrix()
        self.d[b] = t @ dau - dau

    def huong(self, b, x=0, y=0, z=0):
        """Giữ hướng của xương b theo thế giới, ví dụ bàn chân luôn phẳng."""
        cha = self.bien(self.nv.xuong[b][2]).to_quaternion().to_matrix()
        self.q[b] = cha.inverted() @ Euler((x, y, z)).to_matrix()

    def voi(self, b1, b2, dich, khuyu):
        """Gập hai xương b1, b2 để ngọn của b2 chạm `dich`; khớp giữa chĩa về phía `khuyu`."""
        nguoc = self.bien(self.nv.xuong[b1][2]).inverted()
        A, B, C = (Vector(v) for v in (self.nv.xuong[b1][0], self.nv.xuong[b2][0], self.nv.xuong[b2][1]))
        T, k = nguoc @ Vector(dich), nguoc.to_3x3() @ Vector(khuyu)
        l1, l2, d = (B - A).length, (C - B).length, T - A
        xa = min(max(d.length, abs(l1 - l2) + 1e-4), (l1 + l2) * .9995)
        d.normalize()
        k = (k - d * k.dot(d)).normalized()
        doc = (l1 * l1 - l2 * l2 + xa * xa) / (2 * xa)
        B2 = A + d * doc + k * math.sqrt(max(0, l1 * l1 - doc * doc))
        q1 = (B - A).rotation_difference(B2 - A).to_matrix()
        self.q[b1] = q1
        self.q[b2] = (C - B).rotation_difference(q1.inverted() @ (A + d * xa - B2)).to_matrix()


# ===== NHÂN VẬT =====
class NhanVat:
    def __init__(self, ten, file, ti_le=1.0):
        """file: "<bộ>/<tên>", chỗ lưu thì tra trong danh-muc.json."""
        don_canh()
        self.ten, self.file, self.ti_le = ten, file, ti_le
        self.phan, self.xuong, self.nghi, self.dong_tac = [], {}, {}, []
        self.canh = bpy.context.scene
        self.canh.render.fps = 24
        self.vl = {"vai": self._vat_lieu("Vai", .78), "da": self._vat_lieu("Da", .55), "bong": self._vat_lieu("Bong", .16)}

    @staticmethod
    def _vat_lieu(ten, nham):
        v = bpy.data.materials.new(ten)
        v.use_nodes = True
        n = v.node_tree.nodes
        bsdf = next(x for x in n if x.type == "BSDF_PRINCIPLED")
        a = n.new("ShaderNodeVertexColor")
        a.layer_name = "Mau"
        v.node_tree.links.new(a.outputs["Color"], bsdf.inputs["Base Color"])
        bsdf.inputs["Roughness"].default_value = nham
        return v

    def _gan(self, o, xuong, mau, vl, theo_mat=False):
        """xuong: tên xương hoặc {tên: mảng trọng số}. mau: mảng màu theo đỉnh, hoặc theo mặt."""
        me = o.data
        n = len(me.vertices)
        if theo_mat:
            c = np.repeat(mau, [len(p.vertices) for p in me.polygons], 0)
        else:
            chi = np.empty(len(me.loops), int)
            me.loops.foreach_get("vertex_index", chi)
            c = np.broadcast_to(mau, (n, 3))[chi]
        a = me.color_attributes.new("Mau", "FLOAT_COLOR", "CORNER")
        a.data.foreach_set("color", np.concatenate([c, np.ones((len(c), 1))], 1).astype("f4").ravel())
        if isinstance(xuong, str):
            xuong = {xuong: np.ones(n)}
        for ten, w in xuong.items():
            g = o.vertex_groups.new(name=ten)
            for i in np.nonzero(w > .01)[0]:
                g.add([int(i)], float(w[i]), "REPLACE")
        me.materials.clear()
        me.materials.append(self.vl[vl])
        self.phan.append(o)
        return o

    def hoa(self, ds, o_luoi, min_=8, giam=.3, mem_xuong=None, mem_mau=None, vl="da", son=None):
        """Hoà các khối thành một hình liền. son(P, mau) cho phép tô thêm theo toạ độ đỉnh."""
        o = gop([x for k in ds for x in k.luoi()])
        m = o.modifiers.new("Hoa khoi", "REMESH")
        m.mode, m.voxel_size = "VOXEL", o_luoi
        m = o.modifiers.new("Lam min", "SMOOTH")
        m.factor, m.iterations = .5, min_
        m = o.modifiers.new("Giam luoi", "DECIMATE")
        m.ratio = giam
        for md in list(o.modifiers):
            bpy.ops.object.modifier_apply(modifier=md.name)
        P = np.array([v.co for v in o.data.vertices])
        D = np.stack([k.xa(P) for k in ds], 1)

        def mem(k):
            w = np.exp(-(D - D.min(1, keepdims=True)) / k)
            return w / w.sum(1, keepdims=True)

        W = mem(mem_xuong or o_luoi * 1.5)
        mau = mem(mem_mau or o_luoi * .6) @ np.stack([ma_mau(k.mau) for k in ds])
        if son:
            mau = son(P, mau)
        nhom = {t: W[:, [i for i, k in enumerate(ds) if k.xuong == t]].sum(1) for t in {k.xuong for k in ds}}
        return self._gan(o, nhom, mau, vl)

    def cau(self, tam, r, xuong, mau, vl="da", xoay=(0, 0, 0), chi_tiet=3):
        """Một khối bầu dục rời."""
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=chi_tiet, radius=1)
        o = bpy.context.object
        x = xoay if isinstance(xoay, Matrix) else Euler(xoay).to_matrix()
        o.data.transform(Matrix.Translation(tam) @ x.to_4x4() @ Matrix.Diagonal((*r, 1)))
        return self._gan(o, xuong, ma_mau(mau), vl)

    def ong(self, diem, r, xuong, mau, vl="vai", canh=10, ngang=None, mep=0, doi=None, dau_kin=True):
        """Ống uốn theo đường điểm.

        r: số, danh sách số, hoặc danh sách (bán kính ngang, bán kính dày).
        xuong: tên xương, hoặc mốc [(t, xương), ...] để chuyển dần dọc ống (t từ 0 đến 1).
        mau: mã màu, cặp màu chuyển dần, hoặc hàm (i, j) trả về màu của từng mặt.
        ngang: hướng của bán kính ngang. mep: độ dày mép vải ở đầu hở. doi: ma trận đặt lại vị trí.
        """
        diem = [np.array(d, float) for d in diem]
        n0 = len(diem)
        r = [r] * n0 if np.isscalar(r) else list(r)
        r = [np.array((x, x) if np.isscalar(x) else x, float) for x in r]
        tt = np.gradient(np.array(diem), axis=0)
        tt /= np.linalg.norm(tt, axis=1, keepdims=True) + 1e-12
        if mep:  # gấp mép vào trong để ống tay, gấu quần trông có độ dày
            lui = min(.045, .4 * np.linalg.norm(diem[-1] - diem[0]))
            diem += [diem[-1], diem[-1] - tt[-1] * lui]
            r += [r[-1] - mep, r[-1] - mep * 1.6]
            tt = np.concatenate([tt, [tt[-1], tt[-1]]])
        n = len(diem)
        dai = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(diem[:n0], axis=0), axis=1))])
        T = list(dai / dai[-1]) + [1] * (n - n0)
        chuan = np.array(ngang, float) if ngang is not None else np.cross(tt[0], (0, 0, 1.0) if abs(tt[0][2]) < .9 else (1.0, 0, 0))
        v, f = [], []
        for i in range(n):
            goc = np.array(ngang, float) if ngang is not None else chuan
            chuan = goc - tt[i] * (goc @ tt[i])
            chuan /= np.linalg.norm(chuan)
            b = np.cross(tt[i], chuan)
            for j in range(canh):
                a = tau * j / canh
                v.append(diem[i] + r[i][0] * cos(a) * chuan + r[i][1] * sin(a) * b)
        for i in range(n - 1):
            for j in range(canh):
                k = (j + 1) % canh
                f.append((i * canh + j, i * canh + k, (i + 1) * canh + k, (i + 1) * canh + j))
        nap = []
        if dau_kin:
            nap = [tuple(range(canh))[::-1], tuple(range((n - 1) * canh, n * canh))]
        me = bpy.data.meshes.new("ong")
        me.from_pydata([tuple(map(float, x)) for x in v], [], f + nap)
        if doi is not None:
            me.transform(doi)
        me.update()
        o = bpy.data.objects.new("ong", me)
        self.canh.collection.objects.link(o)
        t = np.repeat(T, canh)
        if not isinstance(xuong, str):
            moc = [m[0] for m in xuong]
            xuong = {b: np.sum([np.interp(t, moc, [float(i == j) for j in range(len(moc))])
                                for i, (_, c) in enumerate(xuong) if c == b], 0) for b in {m[1] for m in xuong}}
        if callable(mau):
            c = [ma_mau(mau(min(i, n0 - 2), j)) for i in range(n - 1) for j in range(canh)]
            c += [c[0], c[-1]] if nap else []
            return self._gan(o, xuong, np.array(c), vl, True)
        if isinstance(mau, tuple):
            return self._gan(o, xuong, ma_mau(mau[0]) * (1 - t[:, None]) + ma_mau(mau[1]) * t[:, None], vl)
        return self._gan(o, xuong, ma_mau(mau), vl)

    def cham(self, o, tu, huong=(0, 1, 0)):
        """Điểm và pháp tuyến nơi tia từ `tu` chạm bề mặt o."""
        co, vt, ph, _ = o.ray_cast(Vector(tu), Vector(huong))
        if not co:
            raise ValueError(f"Tia từ {tuple(tu)} không chạm hình")
        return vt, ph

    def dan(self, o, tu, r, xuong, mau, huong=(0, 1, 0), vl="bong", lun=0.0, nghieng=0, chi_tiet=3):
        """Dán một nốt dẹt (rộng, cao, dày) nằm sát bề mặt o: mắt, má, cúc áo."""
        vt, ph = self.cham(o, tu, huong)
        y = -ph
        x = y.cross(Vector((0, 0, 1))).normalized()
        m = Matrix((x, y, x.cross(y))).transposed() @ Matrix.Rotation(nghieng, 3, "Y")
        return self.cau(vt - ph * lun, (r[0], r[2], r[1]), xuong, mau, vl, m, chi_tiet)

    def net(self, o, ds, r, xuong, mau, huong=(0, 1, 0), vl="da", noi=0.0, canh=6):
        """Nét vẽ nổi nằm sát bề mặt o: miệng, lông mày, đường may."""
        d = []
        for tu in ds:
            vt, ph = self.cham(o, tu, huong)
            d.append(vt + ph * noi)
        return self.ong(d, r, xuong, mau, vl, canh)

    # ----- Hoàn thiện -----
    def _to_bong(self, o, so_tia=40, manh=.62):
        """Tính vùng khuất sáng rồi tô vào màu đỉnh, để khe kẽ sẫm và ấm hơn."""
        me = o.data
        # Mắt không đổ bóng lên da, để lúc nhắm mắt không lộ quầng thâm.
        mat = {g.index for g in o.vertex_groups if g.name.startswith("mat_")}
        la_mat = [any(g.group in mat for g in v.groups) for v in me.vertices]
        cay = BVHTree.FromPolygons([v.co for v in me.vertices], [p.vertices for p in me.polygons if not la_mat[p.vertices[0]]])
        co = max(v.co.z for v in me.vertices)
        i = np.arange(so_tia) + .5
        ban, goc = np.sqrt(i / so_tia), i * 2.399963
        tia = [Vector((a * cos(g), a * sin(g), math.sqrt(1 - a * a))) for a, g in zip(ban, goc)]
        ho = np.empty(len(me.vertices))
        for k, v in enumerate(me.vertices):
            q = Vector((0, 0, 1)).rotation_difference(v.normal)
            goc_tia = v.co + v.normal * co * .004
            kin = 0
            for d in tia:
                x = cay.ray_cast(goc_tia, q @ d, co * .22)[3]
                if x is not None:
                    kin += 1 - x / (co * .22)
            ho[k] = 1 - manh * kin / so_tia
        N = np.array([v.normal for v in me.vertices])
        sang = np.clip(ho, .42, 1) * (.90 + .12 * (N[:, 2] * .5 + .5))
        am = np.stack([sang ** .8, sang, sang ** 1.2], 1)
        chi = np.empty(len(me.loops), int)
        me.loops.foreach_get("vertex_index", chi)
        c = np.empty(len(chi) * 4, "f4")
        me.color_attributes["Mau"].data.foreach_get("color", c)
        c = c.reshape(-1, 4)
        c[:, :3] = np.clip(c[:, :3] * am[chi], 0, 1)
        me.color_attributes["Mau"].data.foreach_set("color", c.ravel())

    def dung_xuong(self):
        """Gộp mọi phần thành một mesh, tạo bộ xương từ self.xuong và gắn hai thứ vào nhau."""
        o = self.mesh = gop(self.phan)
        o.name = o.data.name = self.ten
        bpy.ops.object.shade_smooth_by_angle(angle=math.radians(50))
        self._to_bong(o)
        o.data.color_attributes.active_color_name = "Mau"
        o.data.color_attributes.render_color_index = o.data.color_attributes.active_color_index
        o.data.transform(Matrix.Scale(self.ti_le, 4))

        arm = bpy.data.armatures.new(f"Xuong {self.ten}")
        rig = self.rig = bpy.data.objects.new(f"Bo xuong {self.ten}", arm)
        self.canh.collection.objects.link(rig)
        bpy.ops.object.select_all(action="DESELECT")
        rig.select_set(True)
        bpy.context.view_layer.objects.active = rig
        bpy.ops.object.mode_set(mode="EDIT")
        for ten, (a, b, cha) in self.xuong.items():
            e = arm.edit_bones.new(ten)
            e.head, e.tail = Vector(a) * self.ti_le, Vector(b) * self.ti_le
            if cha:
                e.parent = arm.edit_bones[cha]
        bpy.ops.object.mode_set(mode="OBJECT")
        thieu = {g.name for g in o.vertex_groups} - set(self.xuong)
        if thieu:
            raise ValueError(f"Chưa khai báo xương: {thieu}")
        rig.show_in_front = True
        o.parent = rig
        o.modifiers.new("Bo xuong", "ARMATURE").object = rig
        self.nghi = {b.name: b.matrix_local.to_3x3() for b in arm.bones}

    def ghi(self, ten, ham, so_khung, buoc=1):
        """Ghi một động tác. ham(p, t) đặt tư thế p tại thời điểm t từ 0 đến 1."""
        act = bpy.data.actions.new(ten)
        act.use_fake_user = True
        self.rig.animation_data_create().action = act
        for f in range(0, so_khung + 1, buoc):
            p = Dang(self)
            ham(p, f / so_khung)
            for pb in self.rig.pose.bones:
                r = self.nghi[pb.name]
                pb.rotation_mode = "QUATERNION"
                truoc = pb.rotation_quaternion.copy()
                q = p.q.get(pb.name, Matrix.Identity(3))
                pb.rotation_quaternion = (r.inverted() @ q @ r).to_quaternion()
                if f and truoc.dot(pb.rotation_quaternion) < 0:
                    pb.rotation_quaternion.negate()
                pb.location = r.inverted() @ p.d.get(pb.name, Vector()) * self.ti_le
                ng, ca = p.g.get(pb.name, (1, 1))
                pb.scale = (ng, ca, ng)
                for kenh in ("location", "rotation_quaternion", "scale"):
                    pb.keyframe_insert(kenh, frame=f + 1)
        self.dong_tac.append(act)

    def luu(self):
        """Thêm đèn, máy quay, rồi lưu .blend và xuất .glb."""
        self.rig.animation_data.action = self.dong_tac[0]
        c = self.canh
        c.frame_start, c.frame_end = 1, int(self.dong_tac[0].frame_range[1])
        c.frame_set(1)
        cao = max(v.co.z for v in self.mesh.data.vertices)
        den = bpy.data.objects.new("Den", bpy.data.lights.new("Den", "SUN"))
        den.data.energy, den.rotation_euler = 3, (.8, .2, -.5)
        c.collection.objects.link(den)
        mq = bpy.data.objects.new("May quay", bpy.data.cameras.new("May quay"))
        mq.location = Vector((1.5, -2.6, 1.1)) * cao
        mq.rotation_euler = (Vector((0, 0, cao * .5)) - mq.location).to_track_quat("-Z", "Y").to_euler()
        c.collection.objects.link(mq)
        c.camera = mq
        cho = kho.duong(*self.file.split("/"))
        blend, dich = kho.BLEND / f"{cho}.blend", kho.MO_HINH / f"{cho}.glb"
        for f in (blend, dich):
            f.parent.mkdir(parents=True, exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=str(blend))
        bpy.ops.object.select_all(action="DESELECT")
        self.rig.select_set(True)
        self.mesh.select_set(True)
        # Ghi ra file tạm rồi đổi tên, để trang xem không đọc trúng file dở dang.
        tam = dich.with_name("_dang-xuat.glb")
        bpy.ops.export_scene.gltf(filepath=str(tam), export_format="GLB", use_selection=True,
                                  export_animations=True, export_animation_mode="ACTIONS")
        os.replace(tam, dich)
        print("XONG:", dich, "| so tam giac:", sum(len(p.vertices) - 2 for p in self.mesh.data.polygons))
