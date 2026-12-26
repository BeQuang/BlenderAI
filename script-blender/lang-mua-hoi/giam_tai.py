"""Giảm tam giác cho mẫu nặng mà mắt không thấy: gọi giam(k) ngay sau khi tạo Khoi, mã dựng hình bên dưới giữ nguyên.

Hộp mảnh bỏ mép vát (44 còn 12 tam giác); ống, cột, vành, cầu chỉ giữ số cạnh vừa đủ để lệch khỏi hình tròn không quá `sai` mét.
"""
import math

import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from thu_vien import TAU, Khoi, _cau, mau, xoay


def giam(k, sai=.004, be=.06, it=4, chia=1.6, khuat=.6):
    """sai: độ lệch cho phép so với hình tròn thật (4 mm là khoảng 1 điểm ảnh khi đứng cách 3 m).
    be: hộp có bề mỏng nhất dưới cỡ này, hoặc mép vát bé hơn 3 lần sai, thì thành hộp phẳng. it: số cạnh tròn ít nhất. chia: đoạn dài nhất giữa hai đỉnh, để bóng khe còn chỗ đậu.
    khuat: bỏ các mặt bị vật đặc che kín mọi phía trong tầm này (mặt áp tường, mặt chôn trong khối khác); 0 là giữ hết."""
    k.sai, k.be, k.it, k.chia_, k.khuat = sai, be, it, chia, khuat
    k.__class__ = _Giam if type(k) is Khoi else type("Giam" + type(k).__name__, (_Giam, type(k)), {})
    k._dang = None
    return k


class _Giam(Khoi):
    def _canh(self, r):
        r = max(r * self.S, 1e-5)
        return max(self.it, math.ceil(math.pi / math.acos(max(0, 1 - self.sai / r)))) if self.sai < r else self.it

    def xong(self, *a, **kw):
        if self.khuat:
            self._bo_khuat(kw.get("dat", True))
        return super().xong(*a, **kw)

    def _bo_khuat(self, dat):
        """Bỏ mặt không ai nhìn thấy: từ mặt đó bắn tia ra mọi hướng, tia nào cũng chui vào lòng một khối đặc ở gần thì mặt bị che kín."""
        V, F = np.concatenate(self.V), self.F
        xa = np.zeros(len(F), bool)
        for _, _, f0, so, _, noi in self.D:
            xa[f0:f0 + so] = noi == "xa"
        la_xa = xa.copy()
        for _, _, f0, so, _, _ in self.D:  # chỉ xét khối kín; tấm đơn (kính, nền tối sau cửa, vách) hở một bên nên giữ
            if so < 5:
                xa[f0:f0 + so] = True
        thung = {"kinh", "la", "la-2", "nuoc", "long"}  # nhìn xuyên được
        che = BVHTree.FromPolygons(V.tolist(), [f for i, f in enumerate(F) if not la_xa[i] and self.H[i] not in thung])
        i = np.arange(26) + .5
        cao, goc = 1 - i / 26, i * 2.39996
        TIA = np.stack([np.cos(goc) * np.sqrt(1 - cao ** 2), np.sin(goc) * np.sqrt(1 - cao ** 2), cao], 1)

        def bit(p, h):
            di = 0.0
            for _ in range(6):
                q, n, _, d = che.ray_cast(p, h, self.khuat - di)
                if q is None:
                    return False
                if n.dot(h) > 0:  # chạm từ bên trong ra: phía ngoài nhìn vào thấy mặt này chứ không thấy mặt đang xét
                    return True
                di, p = di + d + 1e-4, q + h * 1e-4
                if di >= self.khuat:
                    return False
            return False
        giu = np.ones(len(F), bool)
        for bat, so_v, f0, so, _, noi in self.D:  # hai đầu mút của thanh mảnh dài
            if noi != "xa" and so == 6 and all(len(f) == 4 for f in F[f0:f0 + so]) and np.ptp(V[bat:bat + so_v], 0).max() > self.sai * 40:
                for j in range(f0, f0 + so):
                    P = V[F[j]]
                    giu[j] = np.linalg.norm(P - np.roll(P, 1, 0), axis=1).max() > self.sai * 8
        for j, f in enumerate(F):
            if xa[j] or not giu[j] or self.H[j] == "kinh":
                continue
            P = V[f]
            n = np.cross(P[1] - P[0], P[2] - P[0]) if len(f) < 4 else np.cross(P[2] - P[0], P[3] - P[1])
            L = np.linalg.norm(n)
            if L < 1e-10:
                giu[j] = False
                continue
            n, tam = n / L, P.mean(0)
            if dat and n[1] < -.95 and P[:, 1].max() < .012:
                giu[j] = False
                continue
            if np.abs((P - tam) @ n).max() > .001 and len(f) > 3:  # mặt vênh (vảy, da thú) thì khó nói bên trong bên ngoài, giữ lại
                continue
            e = np.cross(n, (0, 1, 0) if abs(n[1]) < .9 else (1, 0, 0))
            e /= np.linalg.norm(e)
            H = [Vector(h) for h in TIA @ np.stack([e, np.cross(n, e), n])]
            mau_ = [tam] + [tam + (p - tam) * .94 for p in P] + [tam + ((p + q) / 2 - tam) * .94 for p, q in zip(P, np.roll(P, -1, 0))]
            giu[j] = not all(bit(Vector(p + n * .002), h) for p in mau_ for h in H)
        D, dem = [], np.r_[0, np.cumsum(giu)]
        for bat, so_v, f0, so, nhe, noi in self.D:
            if so and not giu[f0:f0 + so].any():  # mảnh khuất hẳn: cũng bỏ khỏi bản xa
                nhe = None
                noi = "gan"
            D.append((bat, so_v, int(dem[f0]), int(dem[f0 + so] - dem[f0]), nhe, noi))
        self.D = D
        for q in ("F", "O", "H", "U"):
            setattr(self, q, [v for v, g in zip(getattr(self, q), giu) if g])
        self.bo = int((~giu).sum())

    def hop(self, c, x, y, z, w, h, d, rx=0, ry=0, rz=0, vat=None, chia=None, lech=0.0):
        H = np.array([w, h, d], float) / 2
        vat_be = vat is not None and vat * self.S <= self.sai * 3 and np.sort(H)[1] * self.S < self.chia_
        if 2 * H.min() * self.S >= self.be and not vat_be:
            return super().hop(c, x, y, z, w, h, d, rx, ry, rz, vat, max(chia, self.chia_) if chia else chia, lech)
        dai, V, F = int(H.argmax()), [], []
        for ax in range(3):
            u, v = (ax + 1) % 3, (ax + 2) % 3
            n = [max(1, math.ceil(2 * H[q] * self.S / self.chia_ - .01)) if q == dai else 1 for q in (u, v)]
            for s in (1, -1):
                o = len(V)
                for i in range(n[0] + 1):
                    for j in range(n[1] + 1):
                        p = np.zeros(3)
                        p[ax], p[u], p[v] = s * H[ax], H[u] * (2 * i / n[0] - 1), H[v] * (2 * j / n[1] - 1)
                        V.append(p)
                m = n[1] + 1
                F += [[o + i * m + j, o + i * m + m + j, o + i * m + m + j + 1, o + i * m + j + 1][::s] for i in range(n[0]) for j in range(n[1])]
        goc, M = np.array(V), xoay(rx, ry, rz)
        g8 = np.array(list(np.ndindex(2, 2, 2))) * 2.0 - 1
        lay = [int(np.argmin(((goc - q * H) ** 2).sum(1))) for q in g8]
        t = np.array((x, y, z), float)
        nhe = ((M @ (g8 * H).T).T + t, [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]], lay)
        return self.them((M @ goc.T).T + t, F, c, lech=lech, hinh=goc, nhe=nhe)

    def tien(self, c, vong, canh=12, dau=True, tam=(0, 0), nep=0, so_nep=0, cung=None, lech=0.0):
        if cung is None:  # vải xếp nếp: mỗi nếp bốn cạnh, đứng xa thì chỉ cần một đỉnh một lõm
            self._dang = (len(vong), so_nep * (2 if self.sai >= .008 else 4) if so_nep else self._canh(max(max(v[1:3]) for v in vong)), dau)
        return super().tien(c, vong, canh, dau, tam, nep, so_nep, cung, lech)

    def ong(self, c, diem, r, canh=8, c2=None, det=1.0, lech=0.0):
        self._dang = (len(diem), self._canh(float(np.max(r))), True)
        return super().ong(c, diem, r, canh, c2, det, lech)

    def vanh(self, c, x, y, z, R, r, rx=0, ry=0, rz=0, canh=18, ngang=6):
        n, m = min(self._canh(R + r), max(canh, min(40, round(canh * 1.7))) if canh >= 7 else canh), min(max(3, self._canh(r)), 9 if ngang > 5 else ngang)
        a, b = np.meshgrid(np.arange(n) * TAU / n, np.arange(m) * TAU / m, indexing="ij")
        V = np.stack([(R + r * np.cos(b)) * np.sin(a), r * np.sin(b), (R + r * np.cos(b)) * np.cos(a)], -1).reshape(-1, 3)
        F = lambda n, m: [[i * m + j, (i + 1) % n * m + j, (i + 1) % n * m + (j + 1) % m, i * m + (j + 1) % m] for i in range(n) for j in range(m)]
        V = (xoay(rx, ry, rz) @ V.T).T + (x, y, z)
        k1 = min(n, max(6, min(12, n // 2)))
        i1 = [round(q * n / k1) % n * m + round(w * m / 3) % m for q in range(k1) for w in range(3)]
        return self.them(V, F(n, m), c, nhe=(V[i1], F(k1, 3), i1))

    def cau(self, c, x, y, z, rx, ry=None, rz=None, muc=2, xoay_=None, lech=0.0):
        lon = max(rx, ry or 0, rz or 0) * self.S
        thuc = min(4, muc + 1) if lon > .03 and muc < 4 else muc
        can = min(thuc, next((m for m, n in ((1, 5), (2, 11), (3, 24)) if self._canh(lon) <= n), 4))  # số cạnh quanh xích đạo của từng mức
        return super().cau(c, x, y, z, rx, ry, rz, can - 1 if lon > .03 and can < 4 else can, xoay_, lech)

    def them(self, V, F, c="#ffffff", phap=None, lech=0.0, uv=None, vong=0, hinh=None, nhe=None):
        dang, self._dang = self._dang, None
        if dang:
            V = np.asarray(V, float)
            m, can, dau = dang
            canh = len(V) // m
            can = min(can, canh)
            G = V.reshape(m, canh, 3)
            giu = [0]  # bỏ các vòng nằm thẳng hàng giữa hai vòng khác
            for i in range(1, m - 1):
                a, b = G[giu[-1]], G[i + 1]
                cu = G[giu[-1] + 1:i + 1]
                d = b.mean(0) - a.mean(0)
                t = [np.clip((q.mean(0) - a.mean(0)) @ d / (d @ d + 1e-12), 0, 1) for q in cu]
                if np.linalg.norm(b - a, axis=1).max() * self.S > self.chia_ or max(np.linalg.norm(a + (b - a) * s - q, axis=1).max() for s, q in zip(t, cu)) * self.S > self.sai:
                    giu.append(i)
            giu.append(m - 1)
            cot = [round(j * canh / can) % canh for j in range(can)]
            if can < canh or len(giu) < m:
                lay = np.array([i * canh + j for i in giu for j in cot])
                if nhe is not None:
                    p = np.array([[min(range(len(giu)), key=lambda q: abs(giu[q] - i // canh)) * can + round(i % canh * can / canh) % can] for i in nhe[2]])[:, 0]
                    nhe = nhe[0], nhe[1], p
                else:  # hình ít cạnh vốn dùng chung cho bản xa
                    nhe = None
                if not isinstance(c, str) and np.ndim(c) == 2 and len(c) == len(V):
                    c = np.asarray(c)[lay]
                uv = None if uv is None else uv[lay]
                V, n = V[lay], len(giu)
                F = [[i * can + j, i * can + (j + 1) % can, (i + 1) * can + (j + 1) % can, (i + 1) * can + j] for i in range(n - 1) for j in range(can)]
                if dau:
                    F += [list(range(can))[::-1], list(range((n - 1) * can, n * can))]
        return super().them(V, F, c, phap, lech, uv, vong, hinh, nhe)
