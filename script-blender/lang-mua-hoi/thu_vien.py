"""Đồ nghề chung để dựng mô hình cho game Làng Mùa Hội.

Mọi toạ độ viết theo hệ của game: x sang đông, y lên trời, z ra phía mặt tiền.
Hàm `_bl` đổi sang hệ của Blender ở một chỗ duy nhất.
Mỗi mặt có một "ô màu": ô `goc` giữ nguyên màu, các ô khác (tuong, mai, ao, quan...) để trắng
rồi game nhân màu vào, nhờ vậy một mô hình dùng được cho nhiều nhà, nhiều bộ áo.
Mỗi mặt cũng có một chất liệu, đặt bằng `with k.chat("go"):`, tên lấy trong chat.py. UV tự tính theo mét.
Mỗi mô hình ra hai file: bản đầy đủ ở mo-hinh/, bản nhẹ để vẽ ở xa ở mo-hinh-xa/ (hình rút gọn, chỉ màu đỉnh).
"""
import json
import math
import os
import struct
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
import chat as bang_chat  # noqa: E402

TAU = 2 * math.pi
rng = np.random.default_rng(7)
rng_uv = np.random.default_rng(11)  # riêng cho vân, để không đổi dáng các mô hình rải ngẫu nhiên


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


_doan, MAU_XEM = {}, {}
MAC_DINH = {"toi": "son", "trang": "son", "xam": "son", "nau": "go-tron", "be": "son", "vang": "son", "xanh-la": "son", "xanh": "son", "tim": "son", "do": "son"}
O_CHAT = {"tuong": "voi", "mai": "dat-nung", "ao": "vai", "quan": "vai", "dai": "vai", "mu": "tranh", "toc": "long", "da": "da-nguoi", "den": "nhua", "sang": "nhua"}


def mac_dinh(tat=None, mau_o=None, **theo_mau):
    """mau_o: màu nhuộm sẵn của các ô khi xem riêng, cho mọi mô hình của script.
    Chất liệu cho các hình không ghi `k.chat`, chọn theo nhóm màu: toi, trang, xam, nau, be, vang, xanh_la, xanh, tim, do. tat: mọi nhóm còn lại."""
    _doan.clear()
    MAU_XEM.clear()
    MAU_XEM.update(mau_o or {})
    _doan.update({k: tat or v for k, v in MAC_DINH.items()} | {k.replace("_", "-"): v for k, v in theo_mau.items()})


def nhom_mau(c):
    """Nhóm màu của một màu tuyến tính."""
    import colorsys
    h, s, v = colorsys.rgb_to_hsv(*(float(x) ** (1 / 2.2) for x in np.clip(c, 0, 1)))
    h *= 360
    if v < .24:
        return "toi"
    if s < .17:
        return "trang" if v > .8 else "xam"
    if 14 <= h < 46:
        return "nau" if v < .74 else "be"
    return "vang" if 46 <= h < 66 else "xanh-la" if 66 <= h < 165 else "xanh" if 165 <= h < 262 else "tim" if 262 <= h < 338 else "do"


def doan_chat(c, o="goc"):
    """Chất liệu đoán theo màu, và màu đã bớt gắt cho gần với vật thật."""
    m = mau(c)
    if o != "goc":
        return O_CHAT.get(o, "son"), c
    if not _doan:
        mac_dinh()
    ch = _doan[nhom_mau(m.reshape(-1, 3).mean(0))]
    xam = (m * (.3, .59, .11)).sum(-1, keepdims=True)
    return ch, (xam + (m - xam) * .8) * .9


class Khoi:
    """Gom nhiều hình nhỏ thành một mô hình."""

    def __init__(self, ten):
        self.ten, self.V, self.C, self.N, self.F, self.O, self.W, self.n = ten, [], [], [], [], [], [], 0
        self.R, self.T, self.S = np.eye(3), np.zeros(3), 1.0
        self.o_mau, self.xuong = "goc", None
        self.H, self.U, self.D = [], [], []  # chất liệu từng mặt, UV từng góc mặt, và các mảnh (để rút gọn cho bản xa)
        self.chat_lieu, self.co_van, self.huong_van, self.noi_ve = None, 1.0, None, "ca-hai"  # None: đoán theo màu
        self.bam_bui = .6  # 0: sạch tinh
        self.mau_san = dict(MAU_XEM)  # màu nhuộm sẵn của các ô khi xem riêng, ví dụ {"tuong": "#d8b27a"}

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
    def chat(self, ten, co=1.0, huong=None):
        """Chất liệu của các hình bên trong (xem chat.py). co: phóng to vân. huong: trục x, y, z mà thớ chạy dọc theo."""
        assert bang_chat.co_chat(ten), f"Không có chất liệu {ten}"
        old = self.chat_lieu, self.co_van, self.huong_van
        self.chat_lieu, self.co_van, self.huong_van = ten, co, huong
        yield self
        self.chat_lieu, self.co_van, self.huong_van = old

    @contextmanager
    def chi(self, noi):
        """noi = "gan": chỉ có trong bản đầy đủ (chi tiết nhỏ, lá vẽ bằng ảnh). noi = "xa": chỉ có trong bản nhẹ."""
        assert noi in ("gan", "xa")
        old, self.noi_ve = self.noi_ve, noi
        yield self
        self.noi_ve = old

    @contextmanager
    def theo(self, xuong):
        """Gắn các hình bên trong vào xương: tên xương, hoặc hàm (V) -> {xương: trọng số}."""
        old, self.xuong = self.xuong, xuong
        yield self
        self.xuong = old

    def them(self, V, F, c="#ffffff", phap=None, lech=0.0, uv=None, vong=0, hinh=None, nhe=None):
        """phap: pháp tuyến tự đặt (lá, cỏ). lech: màu lệch ngẫu nhiên từng khối cho bớt đều.

        uv: UV từng đỉnh, tính bằng mét (bảng lá thì 0..1); bỏ trống thì chiếu theo mặt. vong: chu vi, khi hình khép kín quanh trục u.
        hinh: toạ độ trước khi xoay, để vân đi theo hình. nhe: (V, F, số thứ tự đỉnh gốc để lấy màu) thay cho hình này ở bản xa."""
        V = np.asarray(V, float)
        F = [list(map(int, f)) for f in F]
        if self.chat_lieu is None:
            ch, c = doan_chat(c, self.o_mau)
            with self.chat(ch):
                return self.them(V, F, c, phap, lech, uv, vong, hinh, nhe)
        self._van(V if hinh is None else np.asarray(hinh, float), F, uv, vong)
        if nhe is not None:
            nhe = (self.R @ (np.asarray(nhe[0], float) * self.S).T).T + self.T, nhe[1], np.asarray(nhe[2], int), nhe[3] if len(nhe) > 3 else None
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
            self.H.append(self.chat_lieu)
        self.D.append((self.n, len(V), len(self.F) - len(F), len(F), nhe, self.noi_ve))
        w = self.xuong(V) if callable(self.xuong) else {self.xuong: np.ones(len(V))} if self.xuong else {}
        self.W.append((self.n, len(V), w))
        self.n += len(V)
        return self

    def _van(self, P, F, uv, vong):
        """UV từng góc mặt. Gỗ thì thớ chạy dọc cạnh dài nhất của khối."""
        if self.chat_lieu in bang_chat.CO_LA and uv is not None:
            uv = np.asarray(uv, float)
            self.U += [uv[f] for f in F]
            return
        co = bang_chat.CO_ANH.get(self.chat_lieu, (1,))[0] * self.co_van
        lech = rng_uv.random(2) if self.chat_lieu in ("go", "go-tron", "da", "dat-nung", "vo-cay") else np.zeros(2)
        if uv is not None:
            uv = np.asarray(uv, float) * self.S
            if vong:  # chu vi phải là số lần lặp nguyên để không hở mí
                lan = max(1, round(vong * self.S / co))
                uv = np.c_[uv[:, 0] / (vong * self.S) * lan, uv[:, 1] / co]
            else:
                uv, lan = uv / co, 0
            for f in F:
                q = uv[f].copy()
                if lan and np.ptp(q[:, 0]) > lan / 2:
                    q[q[:, 0] < lan / 2, 0] += lan
                self.U.append(q + lech)
            return
        doc = {"x": 0, "y": 1, "z": 2}.get(self.huong_van)
        if doc is None and self.chat_lieu in ("go", "go-tron") and len(P):
            doc = int(np.argmax(np.ptp(P, 0)))
        for f in F:
            p = P[f]
            n = np.zeros(3)
            for i in range(1, len(f) - 1):
                n += np.cross(p[i] - p[0], p[i + 1] - p[0])
            ax = int(np.argmax(np.abs(n)))
            a, b = [(2, 1), (0, 2), (0, 1)][ax]
            if doc is not None and doc != ax:
                a, b = 3 - ax - doc, doc
            s = np.sign(n[ax]) or 1
            q = p[:, [a, b]] * self.S / co
            if ax == 0:
                q[:, 0] *= -s
            elif ax == 2:
                q[:, 0] *= s
            else:
                q[:, 1] *= -s
            self.U.append(q + lech)

    # ----- hình cơ bản -----
    def hop(self, c, x, y, z, w, h, d, rx=0, ry=0, rz=0, vat=None, chia=None, lech=0.0):
        """Hộp vát cạnh. `chia` là cỡ ô lưới lớn nhất, để bóng đổ mềm trên mảng tường rộng."""
        H = np.array([w, h, d], float) / 2
        if chia is None and max(w, h, d) > 1.6:
            chia = max(.8, max(w, h, d) / 10)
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
        goc, M = np.array(V), xoay(rx, ry, rz)
        g8 = np.array(list(np.ndindex(2, 2, 2))) * 2.0 - 1
        lay = [int(np.argmin(((goc - q * H) ** 2).sum(1))) for q in g8]
        nhe = ((M @ (g8 * H).T).T + (x, y, z), [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]], lay)
        return self.them((M @ goc.T).T + (x, y, z), F, c, lech=lech, hinh=goc, nhe=nhe)

    def tien(self, c, vong, canh=12, dau=True, tam=(0, 0), nep=0, so_nep=0, cung=None, lech=0.0):
        """Tiện tròn theo trục đứng. vong: [(y, rx, rz)] hoặc [(y, r)] từ dưới lên, thêm (.., dx, dz) để uốn.
        nep, so_nep: độ sâu và số nếp gấp vải (nhân với hệ số dưới nhiều trên ít). cung: (góc đầu, góc cuối)."""
        vong = [(v[0], v[1], v[1], 0, 0) if len(v) == 2 else (*v, 0, 0) if len(v) == 3 else v for v in vong]
        m = len(vong)
        kin = cung is None
        ban = max(max(v[1], v[2]) for v in vong) * self.S
        if canh >= 7 and ban > .025:  # tròn hơn; hình cố ý ít cạnh thì giữ
            canh = max(canh, min(40, max(16, canh * 2)), so_nep * 6)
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
        cv = TAU * max(max(v[1], v[2]) for v in vong) if kin else 0
        cao = np.r_[0, np.cumsum([math.hypot(q[0] - p[0], max(q[1], q[2]) - max(p[1], p[2])) for p, q in zip(vong, vong[1:])])]
        uv = np.stack([np.tile(a * (cv or TAU * ban / self.S) / TAU, m), np.repeat(cao, canh)], 1)
        nhe = None
        if kin and dau and canh > 10:
            nhe = *_vong_nhe(V, m, canh, 8 if ban > .3 else 6, dau), (m, canh, dau)
        return self.them(V, F, c, lech=lech, uv=uv, vong=cv, nhe=nhe)

    def tru(self, c, x, y, z, tren, duoi, h, canh=12, lech=0.0):
        """Trụ tròn, tâm ở (x, y, z), mép vát nhẹ."""
        b = min(.03, h * .2, tren * .3 + .001)
        return self.tien(c, [(y - h / 2, duoi * .97 - b * .5), (y - h / 2 + b, duoi), (y + h / 2 - b, tren), (y + h / 2, tren * .97 - b * .5)], canh, tam=(x, z), lech=lech)

    def cau(self, c, x, y, z, rx, ry=None, rz=None, muc=2, xoay_=None, lech=0.0):
        lon = max(rx, ry or 0, rz or 0) * self.S
        muc0, muc = muc, min(4, muc + 1) if lon > .03 and muc < 4 else muc
        P, F = _cau(muc)
        r3 = (rx, rx if ry is None else ry, rx if rz is None else rz)
        V = P * r3
        N1, F1 = _cau(1 if lon > .06 and muc0 > 1 else 0)
        V1 = N1 * r3 * 1.05
        if xoay_:
            V, V1 = (xoay(*xoay_) @ V.T).T, (xoay(*xoay_) @ V1.T).T
        lay = [int(np.argmax(P @ q)) for q in N1]
        r_ = max(r3)
        uv = np.stack([(np.arctan2(P[:, 0], P[:, 2]) + math.pi) * r_, np.arccos(np.clip(-P[:, 1], -1, 1)) * r_], 1)
        return self.them(V + (x, y, z), F, c, lech=lech, uv=uv, vong=TAU * r_, nhe=(V1 + (x, y, z), F1, lay, True))

    def ong(self, c, diem, r, canh=8, c2=None, det=1.0, lech=0.0):
        """Ống uốn theo đường điểm; r là số hoặc danh sách; det < 1 là ống dẹt."""
        P = np.array(diem, float)
        n = len(P)
        r = np.broadcast_to(np.asarray(r, float), (n,))
        if canh >= 5 and r.max() * self.S > .012:
            canh = max(canh, min(24, max(9, round(canh * 1.7))))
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
        cv, dai = TAU * float(r.max()), np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
        uv = np.stack([np.tile(a / TAU * cv, n), np.repeat(dai, canh)], 1)
        V = np.concatenate(V)
        return self.them(V, F, c if c2 is None else tron(c, c2, np.array(T)), lech=lech, uv=uv, vong=cv, nhe=(*_vong_nhe(V, n, canh, 4 if r.max() * self.S < .12 else 6, True), None))

    def vanh(self, c, x, y, z, R, r, rx=0, ry=0, rz=0, canh=18, ngang=6):
        """Vành tròn (bánh xe, vòng tre), mặc định nằm ngang."""
        if canh >= 7:
            canh, ngang = max(canh, min(40, round(canh * 1.7))), max(ngang, 5 if r * self.S < .02 else 9)
        a, b = np.meshgrid(np.linspace(0, TAU, canh, endpoint=False), np.linspace(0, TAU, ngang, endpoint=False), indexing="ij")
        V = np.stack([(R + r * np.cos(b)) * np.sin(a), r * np.sin(b), (R + r * np.cos(b)) * np.cos(a)], -1).reshape(-1, 3)
        F = [[i * ngang + j, ((i + 1) % canh) * ngang + j, ((i + 1) % canh) * ngang + (j + 1) % ngang, i * ngang + (j + 1) % ngang] for i in range(canh) for j in range(ngang)]
        M, k1 = xoay(rx, ry, rz), max(6, min(12, canh // 3))
        i1 = [round(q * canh / k1) % canh * ngang + round(w * ngang / 3) % ngang for q in range(k1) for w in range(3)]
        F1 = [[i * 3 + j, (i + 1) % k1 * 3 + j, (i + 1) % k1 * 3 + (j + 1) % 3, i * 3 + (j + 1) % 3] for i in range(k1) for j in range(3)]
        V = (M @ V.T).T + (x, y, z)
        return self.them(V, F, c, nhe=(V[i1], F1, i1, True))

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
        uv = [(.5 + (p % 2 - .5) * w, t) for p, t in enumerate(T) for w in (.9,)]
        uv[-1] = (.5, 1)
        nn = np.broadcast_to(np.array(phap if phap is not None else up, float), (len(V), 3))
        return self.them(V, F, c if c2 is None else tron(c, c2, np.array(T)), nn, uv=np.array(uv) * (bang_chat.CO_ANH["la-xanh"][0] / self.S if self.chat_lieu == "la-xanh" else dai))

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
    def xong(self, ao=1.2, dam=.75, dat=True, goc_nhon=38, tia=24, sang=.10, xa=None):
        """Tính bóng khe (ambient occlusion) vào màu đỉnh rồi tạo object trong Blender, kèm bản nhẹ.

        xa: số tam giác tối đa của bản nhẹ; bỏ trống thì theo cỡ mô hình. Bóng khe luôn có, vì thiếu nó hình trông như nhựa."""
        dam, tia = max(dam, .55), max(tia, 16)
        V, C, N0 = np.concatenate(self.V), np.concatenate(self.C), np.concatenate(self.N)
        gan = {"F": [], "O": [], "H": [], "U": []}
        nut = np.zeros(len(V), bool)  # đỉnh có trong bản đầy đủ
        for bat, so_v, f0, so_f, _, noi in self.D:
            if noi != "xa":
                nut[bat:bat + so_v] = True
                for k, q in (("F", self.F), ("O", self.O), ("H", self.H), ("U", self.U)):
                    gan[k] += q[f0:f0 + so_f]
        B = np.stack([V[:, 0], -V[:, 2], V[:, 1]], 1)
        cay, C0 = None, C
        C, n, che = self._bong(B, C, N0, gan["F"], ao, dam, dat, tia, sang, self.F)
        # bỏ các đỉnh không dùng rồi dựng lưới
        so = np.cumsum(nut) - 1
        F = [[int(so[i]) for i in f] for f in gan["F"]]
        ob = self._luoi(self.ten, B[nut], F, gan["O"], gan["H"], gan["U"], C[nut], N0[nut], n[nut], goc_nhon)
        for bat, dai, w in self.W:
            for b, gt in w.items():
                g = ob.vertex_groups.get(b) or ob.vertex_groups.new(name=b)
                for i in np.nonzero(gt > .01)[0]:
                    if nut[bat + i]:
                        g.add([int(so[bat + i])], float(gt[i]), "REPLACE")
        tg = sum(len(f) - 2 for f in F)
        co = np.ptp(B[nut], axis=0)
        han = xa or int(np.clip(260 * max(co) ** .9 + 120, 220, 3500))
        ob["ban_xa"], xa_tg = self._ban_xa(B, C, n, han, max(co)), 0
        if ob["ban_xa"]:
            xa_tg = sum(len(p.vertices) - 2 for p in bpy.data.meshes[ob["ban_xa"]].polygons)
        ob["mau_san"] = {k: v for k, v in self.mau_san.items()}
        print(f"  {self.ten}: {tg} tam giác, {len(F and so) and int(nut.sum())} đỉnh, {len(ob.data.materials)} vật liệu, bản xa {xa_tg}", flush=True)
        return ob

    def _bong(self, B, C, N0, F, ao, dam, dat, tia, sang, tat_ca):
        """Pháp tuyến từng đỉnh và màu đã nhân bóng khe. Đỉnh của phần chỉ có ở bản xa cũng được tính."""
        n = np.zeros((len(B), 3))
        for so in {len(f) for f in tat_ca}:
            f = np.array([q for q in tat_ca if len(q) == so])
            p = B[f]
            m = sum(np.cross(p[:, i] - p[:, 0], p[:, i + 1] - p[:, 0]) for i in range(1, so - 1))
            for i in range(so):
                np.add.at(n, f[:, i], m)
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
        tay = ~np.isnan(N0[:, 0])
        nb = np.stack([N0[:, 0], -N0[:, 2], N0[:, 1]], 1)
        n[tay] = nb[tay] / (np.linalg.norm(nb[tay], axis=1, keepdims=True) + 1e-9)
        day = B[:, 2].min() - .001
        cay = BVHTree.FromPolygons(B.tolist() + [[-60, -60, day], [60, -60, day], [60, 60, day], [-60, 60, day]],
                                   F + ([[len(B), len(B) + 1, len(B) + 2, len(B) + 3]] if dat else []))
        k = np.arange(tia) + .5
        ph, r = k * 2.39996, np.sqrt(k / tia)
        H = np.stack([np.cos(ph) * r, np.sin(ph) * r, np.sqrt(1 - r * r)], 1)
        t = np.cross(n, np.where(np.abs(n[:, 2:]) < .9, [[0, 0, 1.0]], [[1.0, 0, 0]]))
        t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-9
        b = np.cross(n, t)
        che, P, nho, ban = np.zeros(len(B)), B + n * .006, {}, cay.ray_cast
        khoa = np.round(np.c_[B * 200, n * 8]).astype(int)
        bo_qua = os.environ.get("CHI") and self.ten not in os.environ["CHI"].split()
        for i, q in enumerate(map(tuple, () if bo_qua else khoa)):  # đỉnh trùng chỗ, cùng hướng thì tính một lần
            if q in nho:
                che[i] = nho[q]
                continue
            p, s = Vector(P[i]), 0
            for d in (H[:, :1] * t[i] + H[:, 1:2] * b[i] + H[:, 2:] * n[i]).tolist():
                x = ban(p, d, ao)[3]
                if x is not None:
                    s += 1 - x / ao
            che[i] = nho[q] = s / tia
        am = np.clip(1 - dam * che * 1.35, .28, 1)
        # vùng tối ngả ấm, mặt trên hứng sáng: cùng kiểu tô với nghê con
        am = am * (1 - sang + sang * (n[:, 2] + 1))
        C = C * np.stack([am ** .82, am, am ** 1.12], 1)
        cao = np.ptp(B[:, 2])
        if self.bam_bui and dat and cao > 1.2:  # chân công trình ám bụi đất, mảng lớn loang nhẹ
            g = np.sin(B[:, 0] * 1.7 + B[:, 1] * 2.3) * .5 + np.sin(B[:, 0] * 5.1 - B[:, 1] * 3.7 + B[:, 2] * 2.9) * .3 + np.sin(B[:, 2] * 7.3 + B[:, 0] * 9.1) * .2
            b = self.bam_bui * np.exp(-(B[:, 2] - B[:, 2].min()) / .45) * (.75 + .25 * g)
            C = C * (1 - .05 * (g + 1) * self.bam_bui)[:, None] * (1 - b[:, None] * (1 - np.array([.62, .5, .36])))
        return C, n, che

    def _gop_chat(self, B, F, O, H):
        """Chất liệu chỉ chiếm vài mảnh bé xíu thì gộp vào "son": bớt một lần vẽ mà mắt không thấy khác."""
        dt = np.array([np.linalg.norm(sum(np.cross(B[f[i]] - B[f[0]], B[f[i + 1]] - B[f[0]]) for i in range(1, len(f) - 1))) for f in F])
        tong, nhom, ra = dt.sum(), {}, list(H)
        for i, k in enumerate(zip(O, H)):
            nhom.setdefault(k, []).append(i)
        for (o, h), ds in nhom.items():
            if o == "goc" and h not in ("son", "kinh", "kinh-trong", "nuoc") and h not in bang_chat.CO_LA and dt[ds].sum() < tong * .008 and len(nhom) > 4:
                for i in ds:
                    ra[i] = "son"
        return ra

    def _luoi(self, ten, B, F, O, H, U, C, N0, n, goc_nhon):
        me = bpy.data.meshes.new(ten)
        me.from_pydata(B.tolist(), [], F)
        me.validate(clean_customdata=False)
        assert len(me.polygons) == len(F), (ten, len(me.polygons), len(F), "có mặt trùng đỉnh hoặc trùng nhau")
        H = self._gop_chat(B, F, O, H)
        ds = sorted(set(zip(O, H)), key=lambda s: (s[0] != "goc", s))
        for o, h in ds:
            me.materials.append(vat_lieu(f"{o}.{h}", self.mau_san.get(o)))
        me.polygons.foreach_set("material_index", [ds.index(s) for s in zip(O, H)])
        me.polygons.foreach_set("use_smooth", [True] * len(F))
        g = np.concatenate([np.asarray(f) for f in F])
        tb = np.repeat(np.array([bang_chat.trung_binh(h) for h in H]), [len(f) for f in F], 0)
        a = me.color_attributes.new("Mau", "FLOAT_COLOR", "CORNER")  # đã chia màu trung bình của ảnh
        a.data.foreach_set("color", np.c_[np.clip(C[g] / tb, 0, 1), np.ones(len(g))].astype("f4").ravel())
        me.color_attributes.active_color_name = "Mau"
        me.uv_layers.new(name="UV").data.foreach_set("uv", np.concatenate(U).astype("f4").ravel())
        me.set_sharp_from_angle(angle=math.radians(goc_nhon))
        ob = bpy.data.objects.new(ten, me)
        bpy.context.scene.collection.objects.link(ob)
        tay = ~np.isnan(N0[:, 0])
        if tay.any():
            goc = np.empty(len(me.loops) * 3, "f4")
            me.corner_normals.foreach_get("vector", goc)
            goc = goc.reshape(-1, 3).copy()
            goc[tay[g]] = n[g][tay[g]]
            me.normals_split_custom_set([tuple(v) for v in goc])
        else:
            m = ob.modifiers.new("Phap tuyen", "WEIGHTED_NORMAL")
            m.keep_sharp, m.weight = True, 60
        return ob

    def _ban_xa(self, B, C, n, han, co):
        """Bản nhẹ: bỏ mảnh nhỏ, thay khối tròn bằng khối ít cạnh, cần thì gộp bớt lưới. Trả về tên lưới."""
        if self.xuong or any(w for _, _, w in self.W):
            return ""
        manh = []
        for bat, so_v, f0, so_f, nhe, noi in self.D:
            if noi == "gan" or not so_v:
                continue
            la = {self.H[f0]} & set(bang_chat.CO_LA) if so_f else True
            if la:
                continue
            V, F, c = B[bat:bat + so_v], [[i - bat for i in f] for f in self.F[f0:f0 + so_f]], C[bat:bat + so_v]
            if nhe and nhe[3] and np.sort(np.ptp(V, axis=0))[1] > .3 * co:  # khối tròn chiếm phần lớn mô hình: rút từ hình thật, kẻo quả bóng thành khối hộp
                if nhe[3] is True:
                    V, F, c = _rut_khoi(V, F, c, max(200, 2 * sum(len(f) - 2 for f in nhe[1])))
                else:
                    V, F, lay = _vong_nhe(V, nhe[3][0], nhe[3][1], min(14, nhe[3][1]), nhe[3][2], .05)
                    c = c[lay]
                nhe = None
            if nhe:
                V, F, c = np.stack([nhe[0][:, 0], -nhe[0][:, 2], nhe[0][:, 1]], 1), [list(f) for f in nhe[1]], c[nhe[2]]
            kich = np.sort(np.ptp(V, axis=0))
            manh.append((V, F, c, self.O[f0:f0 + so_f] if len(F) == so_f else [self.O[f0]] * len(F), math.sqrt(kich[2] * kich[1]), noi))
        # ngưỡng bỏ mảnh tăng dần tới khi vừa hạn mức; mảnh nhỏ hơn 1,2% mô hình ở xa chỉ còn dưới một điểm ảnh
        nguong = co * .012
        so_tg = lambda ds: sum(len(f) - 2 for m in ds for f in m[1])
        giu = [m for m in manh if m[4] >= nguong or m[5] == "xa"]
        while so_tg(giu) > han * 1.25 and nguong < co * .06:
            nguong *= 1.25
            giu = [m for m in manh if m[4] >= nguong or m[5] == "xa"]
        if not giu:
            giu = manh
        if not giu:
            return ""
        k = np.cumsum([0] + [len(m[0]) for m in giu])
        V, C1 = np.concatenate([m[0] for m in giu]), np.concatenate([m[2] for m in giu])
        F, O = [[int(i + k[j]) for i in f] for j, m in enumerate(giu) for f in m[1]], [o for m in giu for o in m[3]]
        me = bpy.data.meshes.new(self.ten + "--xa")
        me.from_pydata(V.tolist(), [], F)
        ds = sorted(set(O), key=lambda s: (s != "goc", s))
        for o in ds:
            me.materials.append(vat_lieu(o))
        me.polygons.foreach_set("material_index", [ds.index(o) for o in O])
        a = me.color_attributes.new("Mau", "FLOAT_COLOR", "POINT")
        a.data.foreach_set("color", np.c_[np.clip(C1, 0, 1), np.ones(len(C1))].astype("f4").ravel())
        me.color_attributes.active_color_name = "Mau"
        tg = sum(len(f) - 2 for f in F)
        if tg > han * 1.1:
            ob = bpy.data.objects.new("tam", me)
            bpy.context.scene.collection.objects.link(ob)
            m = ob.modifiers.new("a", "DECIMATE")
            m.ratio, m.use_collapse_triangulate = han / tg, True
            m2 = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
            bpy.data.objects.remove(ob)
            bpy.data.meshes.remove(me)
            me = m2
            me.name = self.ten + "--xa"
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
        me.set_sharp_from_angle(angle=math.radians(50))
        me.use_fake_user = True
        return me.name


def _rut_khoi(V, F, c, so):
    """Rút một khối còn khoảng `so` tam giác, giữ màu đỉnh."""
    tg = sum(len(f) - 2 for f in F)
    if tg <= so:
        return V, F, c
    me = bpy.data.meshes.new("rut")
    me.from_pydata(V.tolist(), [], F)
    a = me.color_attributes.new("Mau", "FLOAT_COLOR", "POINT")
    a.data.foreach_set("color", np.c_[c, np.ones(len(c))].astype("f4").ravel())
    o = bpy.data.objects.new("rut", me)
    bpy.context.scene.collection.objects.link(o)
    m = o.modifiers.new("a", "DECIMATE")
    m.ratio, m.use_collapse_triangulate = so / tg, True
    m2 = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    V, c = np.empty(len(m2.vertices) * 3, "f4"), np.empty(len(m2.vertices) * 4, "f4")
    m2.vertices.foreach_get("co", V)
    m2.color_attributes["Mau"].data.foreach_get("color", c)
    F = [list(p.vertices) for p in m2.polygons]
    bpy.data.objects.remove(o)
    bpy.data.meshes.remove(me)
    bpy.data.meshes.remove(m2)
    return V.reshape(-1, 3).astype(float), F, c.reshape(-1, 4)[:, :3].astype(float)


def _vong_nhe(V, m, canh, k, dau, sai=.12):
    """Bản ít cạnh của hình gồm m vòng, mỗi vòng `canh` đỉnh: giữ k đỉnh mỗi vòng, bỏ bớt vòng gần thẳng hàng."""
    V = np.asarray(V, float)
    tam = V.reshape(m, canh, 3).mean(1)
    ban = np.linalg.norm(V.reshape(m, canh, 3) - tam[:, None], axis=2).max(1)
    giu, H = [0], np.c_[tam, ban]
    for i in range(1, m - 1):
        a, b = H[giu[-1]], H[i + 1]
        t = np.linalg.norm(tam[i] - a[:3]) / (np.linalg.norm(tam[i] - a[:3]) + np.linalg.norm(b[:3] - tam[i]) + 1e-9)
        if np.linalg.norm(a + (b - a) * t - H[i]) > sai * max(ban.max(), 1e-6):
            giu.append(i)
    if m > 1:
        giu.append(m - 1)
    chon = [round(j * canh / k) % canh for j in range(k)]
    lay = [i * canh + j for i in giu for j in chon]
    F = [[i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j] for i in range(len(giu) - 1) for j in range(k)]
    if dau:
        F += [list(range(k))[::-1], list(range((len(giu) - 1) * k, len(giu) * k))]
    return V[lay], F, lay


_kho = {}


def _cau(muc):
    if muc not in _kho:
        import bmesh
        b = bmesh.new()
        bmesh.ops.create_icosphere(b, subdivisions=muc, radius=1)
        _kho[muc] = np.array([v.co for v in b.verts]), [[v.index for v in f.verts] for f in b.faces]
        b.free()
    return _kho[muc]


def vat_lieu(ten, nhuom=None):
    """Vật liệu "<ô màu>.<chất liệu>" để xem trong Blender; không có phần chất liệu thì là màu đỉnh trơn."""
    v = bpy.data.materials.get(ten)
    if v:
        return v
    o, _, ch = ten.partition(".")
    v = bpy.data.materials.new(ten)
    v.use_nodes = True
    n, l = v.node_tree.nodes, v.node_tree.links
    s = next(x for x in n if x.type == "BSDF_PRINCIPLED")

    def nhan(a, b):
        m = n.new("ShaderNodeMix")
        m.data_type, m.blend_type = "RGBA", "MULTIPLY"
        m.inputs[0].default_value = 1
        l.new(a, m.inputs[6])
        if isinstance(b, tuple):
            m.inputs[7].default_value = b
        else:
            l.new(b, m.inputs[7])
        return m.outputs[2]

    def anh(f, la_mau):
        t = n.new("ShaderNodeTexImage")
        t.image = bpy.data.images.load(str(kho.GOC / "chat-lieu" / f), check_existing=True)
        t.image.colorspace_settings.name = "sRGB" if la_mau else "Non-Color"
        return t
    a = n.new("ShaderNodeVertexColor")
    a.layer_name = "Mau"
    ra = a.outputs["Color"]
    h = nhuom or bang_chat.MAU_O.get(o)
    if h:
        ra = nhan(ra, (*bang_chat.tuyen_tinh(h), 1))
    if ch in bang_chat.CO_ANH:
        ra = nhan(ra, anh(f"{ch}-mau.jpg", True).outputs[0])
        t = n.new("ShaderNodeSeparateColor")
        l.new(anh(f"{ch}-nham.jpg", False).outputs[0], t.inputs[0])
        l.new(t.outputs[1], s.inputs["Roughness"])
        if bang_chat.CO_ANH[ch][3]:
            l.new(t.outputs[2], s.inputs["Metallic"])
        m = n.new("ShaderNodeNormalMap")
        m.inputs[0].default_value = bang_chat.CO_ANH[ch][4]
        l.new(anh(f"{ch}-noi.jpg", False).outputs[0], m.inputs[1])
        l.new(m.outputs[0], s.inputs["Normal"])
    elif ch in bang_chat.CO_LA:
        t = anh(bang_chat.CO_LA[ch], True)
        ra = nhan(ra, t.outputs[0])
        l.new(t.outputs[1], s.inputs["Alpha"])
    else:
        s.inputs["Roughness"].default_value, s.inputs["Metallic"].default_value = bang_chat.CO_TRON.get(ch, (.75, 0))
        if ch == "kinh-trong":
            s.inputs["Alpha"].default_value = bang_chat.DUC_KINH
    l.new(ra, s.inputs["Base Color"])
    if o in bang_chat.TU_SANG:
        l.new(a.outputs["Color"], s.inputs["Emission Color"])
        s.inputs["Emission Strength"].default_value = bang_chat.TU_SANG[o] * (.3 if ch == "kinh" else 1)
    return v


def don_canh():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def _manh_glb(me, xa=False):
    """Lưới Blender thành {vật liệu: (vị trí, pháp tuyến, UV, màu, tam giác)}, đỉnh trùng gộp lại."""
    me.calc_loop_triangles()
    lay = lambda a, ten, k, kieu="f4": (lambda q: (a.foreach_get(ten, q), q.reshape(-1, k))[1])(np.empty(len(a) * k, kieu))
    P, N = lay(me.vertices, "co", 3), lay(me.corner_normals, "vector", 3)
    vi = lay(me.loops, "vertex_index", 1, "i4").ravel()
    mau_ = me.color_attributes["Mau"]
    C = lay(mau_.data, "color", 4)[:, :3]
    if mau_.domain == "POINT":
        C = C[vi]
    U = np.zeros((len(vi), 2), "f4") if xa else lay(me.uv_layers["UV"].data, "uv", 2)
    T, M = lay(me.loop_triangles, "loops", 3, "i4"), lay(me.loop_triangles, "material_index", 1, "i4").ravel()
    G = np.c_[P[vi], N, U, C]
    khoa = np.round(np.c_[P[vi] * 1e4, N * 127, U * 2048, C * 1023]).astype("i8")
    ra = {}
    for i, m in enumerate(me.materials):
        t = T[M == i].ravel()
        if len(t):
            _, dau, ve = np.unique(khoa[t], axis=0, return_index=True, return_inverse=True)
            g = G[t[dau]]
            doi = lambda a: np.stack([a[:, 0], a[:, 2], -a[:, 1]], 1)
            u = g[:, 6:8].copy()
            u[:, 1] = 1 - u[:, 1]  # glTF tính v từ trên xuống
            ra[m.name.rsplit(".0", 1)[0] if m.name[-4:-3] == "." and m.name[-3:].isdigit() else m.name] = doi(g[:, :3]), doi(g[:, 3:6]), u, g[:, 8:11], ve.ravel()
    return ra


def xuat(ten, cach=0.0, blend=True):
    """Xuất từng mô hình trong cảnh thành file riêng, vào đúng loại ghi ở danh-muc.json. `ten` là tên bộ.

    Bản đầy đủ vào mo-hinh/, bản nhẹ vào mo-hinh-xa/ cùng đường dẫn. Bộ có xương (nhan-vat) giữ chung một file.
    Thử nhanh vài mẫu: đặt biến môi trường CHI="ten-1 ten-2". Bỏ qua .blend: KHONG_BLEND=1.
    """
    x = 0
    vat = [o for o in bpy.context.scene.objects if not o.parent]
    co_xuong = any(o.type == "ARMATURE" for o in vat)
    for o in bpy.context.scene.objects:
        if o.type == "MESH" and cach:
            r = max(o.dimensions.x, .3) * cach
            o.location.x = x + r / 2
            x += r
    blend = blend and not os.environ.get("KHONG_BLEND")
    if co_xuong:
        return _xuat_xuong(ten, blend)
    chi, nang, cho_luu = os.environ.get("CHI", "").split(), 0, {}
    ds = [o for o in vat if o.type == "MESH" and (not chi or o.name in chi)]
    dg = bpy.context.evaluated_depsgraph_get()
    for o in ds:
        p = cho_luu[o.name] = kho.duong(ten, o.name)
        sau, mau_o = len(p.split("/")), dict(o.get("mau_san") or {})
        me = o.evaluated_get(dg).to_mesh()
        d = bang_chat.ghi_glb(o.name, _manh_glb(me), sau, mau_o)
        kho.ghi_file(kho.MO_HINH / f"{p}.glb", d)
        nang += len(d)
        if o.get("ban_xa"):
            kho.ghi_file(kho.XA / f"{p}.glb", bang_chat.ghi_glb(o.name, _manh_glb(bpy.data.meshes[o["ban_xa"]], True), sau, mau_o, xa=True))
    if blend:
        kho.tach_blend(cho_luu)
    print("XONG", ten, len(ds), "mô hình,", nang // 1024, "KB")


def _xuat_xuong(ten, blend):
    """Bộ có xương: để Blender ghi lưới, xương, trọng số; rồi thay phần vật liệu cho trỏ tới ảnh dùng chung như các mẫu khác.

    Chất liệu tên "<x>-nhuom" chỉ lấy vân nổi và độ nhám của <x>, vì game nhân thẳng màu nhuộm vào màu đỉnh."""
    with tempfile.TemporaryDirectory() as tam:
        f = Path(tam) / "bo.glb"
        bpy.ops.export_scene.gltf(filepath=str(f), export_format="GLB", export_apply=True, export_animations=False, export_image_format="NONE",
                                  export_vertex_color="ACTIVE", export_all_vertex_colors=False, export_texcoords=True)
        J, B = kho.doc_glb(f.read_bytes())
    cap, anh = "../" * len(kho.duong(ten, ten).split("/")), {}
    J["samplers"], J["images"], J["textures"] = [{"magFilter": 9729, "minFilter": 9987, "wrapS": 10497, "wrapT": 10497}], [], []

    def tro(a):
        if a not in anh:
            anh[a] = len(J["images"])
            J["images"].append({"uri": cap + "chat-lieu/" + a})
            J["textures"].append({"source": anh[a], "sampler": 0})
        return {"index": anh[a]}
    for m in J["materials"]:
        o, _, ch = m["name"].partition(".")
        goc, bang, nhuom = ch.removesuffix("-nhuom"), bang_chat.CO_ANH, ch.endswith("-nhuom")
        r = {"baseColorFactor": [round(float(x), 4) for x in bang_chat.tuyen_tinh(bang_chat.MAU_O.get(o, "#ffffff"))] + [1]}
        r["roughnessFactor"], r["metallicFactor"] = bang[goc][2:4] if goc in bang else bang_chat.CO_TRON.get(ch, (.75, 0))
        moi = {"name": m["name"], "doubleSided": True, "pbrMetallicRoughness": r}
        if goc in bang:
            if not nhuom:
                r["baseColorTexture"] = tro(f"{goc}-mau.jpg")
            r["metallicRoughnessTexture"] = tro(f"{goc}-nham.jpg")
            moi["normalTexture"] = tro(f"{goc}-noi.jpg") | {"scale": bang[goc][4]}
        m.clear()
        m.update(moi)
    if not anh:
        del J["samplers"], J["images"], J["textures"]
    h = json.dumps(J, ensure_ascii=False, separators=(",", ":")).encode()
    h += b" " * (-len(h) % 4)
    B = bytes(B) + b"\0" * (-len(B) % 4)
    d = struct.pack("<4sII", b"glTF", 2, 28 + len(h) + len(B)) + struct.pack("<I4s", len(h), b"JSON") + h + struct.pack("<I4s", len(B), b"BIN\0") + B
    p = kho.duong(ten, ten)
    kho.ghi_file(kho.MO_HINH / f"{p}.glb", d)
    if blend:
        f = kho.BLEND / f"{p}.blend"
        f.parent.mkdir(parents=True, exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=str(f), compress=True)
    print("XONG", ten, len(d) // 1024, "KB")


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
    with k.o(o), k.chat("dat-nung"):
        for mat in range(4):
            dai = w if mat in (0, 2) else d
            n = max(3, round(dai / cot))
            us = np.concatenate([[(i + f) / n for f in (0, .3, .7)] for i in range(n)] + [[1.0]]) * 2 - 1
            go = np.concatenate([[0, 1, 1]] * n + [[0]])  # mỗi viên ba mặt cong, đủ thấy sóng
            ts = np.linspace(0, 1, hang + 1)
            V, C = [], []
            for i, t in enumerate(ts):
                for b in ((0, 1) if 0 < i < hang else (0,)):
                    P = diem(mat, us, np.full(len(us), t))
                    P[:, 1] += go * (.075 * (1 - t * .3) + (.045 if (b or i == 0) else 0))
                    V.append(P)
                    vien = np.repeat(rng_uv.uniform(.8, 1.12, n), 3)  # mỗi viên một sắc, khe đọng rêu
                    vien = np.append(vien, vien[-1])[:, None]
                    reu = (.35 * (1 - go) * (.4 + .6 * rng_uv.random(len(us))) * (1 - .5 * t))[:, None]
                    C.append(np.outer(.70 + .30 * go, mau(c1)) * vien * (1 - reu) + reu * mau("#4d4a34") * .8)
            m, L = len(V), len(us)
            # hàng chẵn là mặt ngói; giữa hai hàng chỉ cần một miếng hình thang bịt đầu mỗi viên, phần dưới đã bị viên dưới che
            F = [[a * L + j, a * L + j + 1, (a + 1) * L + j + 1, (a + 1) * L + j] for a in range(0, m - 1, 2) for j in range(L - 1)]
            dau = [a * L + j + q for a in range(2, m, 2) for j in range(0, L - 1, 3) for q in range(4)]
            F += [[m * L + i, m * L + i + 3, m * L + i + 2, m * L + i + 1] for i in range(0, len(dau), 4)]
            V, C = np.concatenate(V), np.concatenate(C)
            V, C = np.concatenate([V, V[dau]]), np.concatenate([C, C[dau] * .62])
            Lx, hx = 7, (0, hang // 3, 2 * hang // 3, hang)  # bản xa: mái trơn, giữ độ võng
            i1 = [min(m - 1, max(0, 2 * h - 1)) * L + round(j * (L - 1) / (Lx - 1) / 3) * 3 + 1 * (j < Lx - 1) for h in hx for j in range(Lx)]
            V1 = np.concatenate([diem(mat, np.linspace(-1, 1, Lx), np.full(Lx, h / hang)) + (0, .06, 0) for h in hx])
            k.them(V, F, C, nhe=(V1, [[a * Lx + j, a * Lx + j + 1, (a + 1) * Lx + j + 1, (a + 1) * Lx + j] for a in range(3) for j in range(Lx - 1)], i1))
            # mép mái dày: mỗi viên một miếng cong, dưới là dải thẳng
            P = diem(mat, us, np.zeros(len(us)))
            Q = np.concatenate([P + np.outer(go * .12, (0, 1, 0)), P[::3] - (0, day, 0)])
            L = len(P)
            k.them(Q, [[L + j, L + j + 1, 3 * j + 3, 3 * j] for j in range(n)] + [[3 * j, 3 * j + 3, 3 * j + 2, 3 * j + 1] for j in range(n)], mau(c1) * .5)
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
