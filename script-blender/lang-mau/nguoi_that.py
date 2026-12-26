"""Người thật cho Làng mẫu: mượn hình của lang-mua-hoi/nhan_vat.py, nắn theo tuổi và nét từng người, giảm lưới rồi ghép vào Khoi.

Chỉ cần numpy: nhan_vat.py dùng Blender để ghi file, còn hình thì tính bằng numpy, nên ở đây thay bpy bằng đồ giả lúc nạp.
"""
import heapq
import sys
from pathlib import Path
from unittest.mock import MagicMock

import numpy as np

from khoi import mau

MANH = {}  # tên mảnh -> Khoi của thu_vien, còn nguyên lưới gốc
VAI = {"vai": "vai", "vai-nhuom": "vai", "long-nhuom": "da-nguoi", "da-nguoi": "da-nguoi", "cao-su": "da-nguoi", "phang": "nhua", "nhua": "nhua"}
CAM = 1.455  # cao độ cằm của mảnh gốc: đầu thu nhỏ quanh đây


def nap():
    """Nạp hình người một lần, trả sys.modules về như cũ để không vướng Blender thật."""
    if MANH:
        return MANH
    gia = ("bpy", "bmesh", "mathutils", "mathutils.bvhtree")
    cu, truoc, duong = {t: sys.modules.get(t) for t in gia}, set(sys.modules), list(sys.path)
    for t in gia:
        sys.modules[t] = MagicMock()
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lang-mua-hoi"))
    try:
        import thu_vien as tv

        def cau(k, c, x, y, z, rx, ry=None, rz=None, muc=2, xoay_=None, lech=0.0):
            ry, rz = rx if ry is None else ry, rx if rz is None else rz
            n, m = (6, 4) if muc < 2 else (10, 6)
            a, b = np.meshgrid(np.pi * np.arange(m + 1) / m, 2 * np.pi * np.arange(n) / n, indexing="ij")
            P = np.stack([np.sin(a) * np.sin(b) * rx, np.cos(a) * ry, np.sin(a) * np.cos(b) * rz], -1).reshape(-1, 3)
            P = P @ (tv.xoay(*xoay_).T if xoay_ else np.eye(3)) + (x, y, z)
            return k.them(P, [[i * n + j, i * n + n + j, i * n + n + (j + 1) % n, i * n + (j + 1) % n] for i in range(m) for j in range(n)], c)
        tv.Khoi.cau, tv.Khoi.nan = cau, lambda k, *a, **t: k
        tv.Khoi.xong, tv.xuat = lambda k, **_: MANH.__setitem__(k.ten, k), lambda *a, **t: None
        import nhan_vat  # noqa: F401
    finally:
        sys.path[:] = duong
        for t in set(sys.modules) - truoc:
            f = getattr(sys.modules[t], "__file__", None)
            if isinstance(f, str) and "lang-mua-hoi" in f:
                del sys.modules[t]
        for t, m in cu.items():
            sys.modules.pop(t, None)
            if m is not None:
                sys.modules[t] = m
    return MANH


def giam(V, T, dich, trong):
    """Rút lưới còn khoảng `dich` tam giác: gộp dần cạnh ít làm lệch mặt nhất. trong: độ quý từng đỉnh (mặt người thì cao)."""
    T = [list(t) for t in T if len(set(t)) == 3]
    a, b, c = (V[[t[i] for t in T]] for i in range(3))
    n = np.cross(b - a, c - a)
    dt = np.linalg.norm(n, axis=1, keepdims=True)
    n = n / np.maximum(dt, 1e-12)
    p = np.c_[n, -(n * a).sum(1)]
    K = p[:, :, None] * p[:, None, :] * dt[:, None]
    Q, quanh, canh = np.zeros((len(V), 4, 4)), [set() for _ in V], {}
    for i, t in enumerate(T):
        for j in range(3):
            Q[t[j]] += K[i]
            quanh[t[j]].add(i)
            e = tuple(sorted((t[j], t[j - 1])))
            canh[e] = canh.get(e, 0) + 1
    for (u, v), so in canh.items():  # mép hở: giữ bằng một mặt đứng vuông góc
        if so == 1:
            m = n[next(iter(quanh[u] & quanh[v]))]
            q = np.cross(V[v] - V[u], m)
            q = np.append(q, -q @ V[u]) / max(np.linalg.norm(q), 1e-9)
            Q[u] += np.outer(q, q) * 1e-3
            Q[v] += np.outer(q, q) * 1e-3
    H, lan, con = np.c_[V, np.ones(len(V))], [0] * len(V), len(T)

    def day(u, v):
        S = Q[u] + Q[v]
        d = ((V[u] - V[v]) ** 2).sum() * 2e-6
        gu, gv = H[v] @ S @ H[v] + d, H[u] @ S @ H[u] + d  # bỏ u, bỏ v
        gu, gv = gu * trong[u], gv * trong[v]
        heapq.heappush(dong, (gu, u, v, lan[u], lan[v]) if gu < gv else (gv, v, u, lan[v], lan[u]))
    dong = []
    for u, v in canh:
        day(u, v)
    while con > dich and dong:
        _, u, v, lu, lv = heapq.heappop(dong)
        if lan[u] != lu or lan[v] != lv:
            continue
        chung = quanh[u] & quanh[v]
        ku, kv = ({x for i in quanh[w] for x in T[i]} for w in (u, v))
        if not chung or len((ku & kv) - {u, v}) != len(chung):
            continue
        lat = False
        for i in quanh[u] - chung:
            x, y, z = (V[j] for j in T[i])
            x2, y2, z2 = (V[v if j == u else j] for j in T[i])
            n1, n2 = np.cross(y - x, z - x), np.cross(y2 - x2, z2 - x2)
            if n1 @ n2 < .35 * np.sqrt((n1 @ n1) * (n2 @ n2)) + 1e-16:
                lat = True
                break
        if lat:
            continue
        for i in chung:
            for j in T[i]:
                quanh[j].discard(i)
            T[i] = None
            con -= 1
        for i in quanh[u]:
            T[i] = [v if j == u else j for j in T[i]]
            quanh[v].add(i)
        quanh[u] = set()
        Q[v] += Q[u]
        lan[u] += 1
        lan[v] += 1
        for w in {j for i in quanh[v] for j in T[i]} - {v}:
            day(v, w)
    return [t for t in T if t]


def gom(x, y, x0, y0, sx, sy):
    return np.exp(-((np.abs(x) - x0) / sx) ** 2 - ((y - y0) / sy) ** 2)


def net(V, C, la_da, rong=1.0, ham=0.0, ma=0.0, mui=0.0, canh_mui=0.0, cam=0.0, tran=0.0, gia=0.0, tre=0.0, moi=0.0, rau=0.0, mat=1.0):
    """Nét riêng của khuôn mặt, tính trên đầu gốc (mắt ở cao 1,622; cằm 1,455). Số dương là to, nhô, rộng hơn; đơn vị là phần hoặc mét."""
    x, y, z = V.T
    truoc = np.clip((z - .02) / .05, 0, 1)
    g = lambda *q: gom(x, y, *q) * truoc
    dz = mui * g(0, 1.572, .017, .024) + cam * g(0, 1.480, .030, .020) + tran * g(0, 1.71, .07, .035) + moi * g(0, 1.527, .026, .013)
    dz += tre * (-.009 * g(0, 1.585, .016, .030) + .005 * g(.052, 1.555, .026, .028) - .005 * g(0, 1.478, .035, .022) + .004 * g(0, 1.70, .06, .04))
    dz += gia * (-.0065 * g(.058, 1.535, .020, .028) + .0030 * g(.050, 1.588, .020, .014) - .0030 * g(.033, 1.545, .005, .020) - .0025 * g(.040, 1.603, .018, .005) - .003 * g(0, 1.527, .03, .012))
    if la_da:
        dz += gia * .0011 * np.sin((y - 1.69) * 480) * g(0, 1.700, .06, .022)
    mo = 1 + ham * np.exp(-((y - 1.500) / .035) ** 2) + ma * np.exp(-((y - 1.565) / .035) ** 2) + canh_mui * g(.016, 1.565, .014, .013)
    V = np.stack([x * rong * mo, y, z + dz], 1)
    if la_da:
        toi = lambda w, c: 1 - w[:, None] * (1 - np.array(c))
        C = C * toi(np.clip(gia * (.62 * g(.0385 - (y - 1.55) * .25, 1.545, .0045, .024) + .45 * g(.040, 1.600, .017, .005) + .22 * g(.070, 1.618, .010, .010) + .34 * np.maximum(0, np.sin((y - 1.69) * 480)) * g(0, 1.700, .055, .022)), 0, .8), (.55, .42, .36))
        C = C * toi(np.clip(rau * (g(0, 1.482, .062, .028) + .8 * g(0, 1.549, .034, .0065) + .5 * g(.066, 1.52, .022, .03)), 0, 1) * (1 - .9 * g(0, 1.527, .030, .010)), (.62, .64, .70))
        C = C * toi(.30 * g(.0, 1.70, .09, .05) * (1 - tre), (.90, .84, .80)) * toi(.35 * g(.06, 1.575, .022, .02), (1, .82, .78))
    return V, C


Y_CU = [0, .45, .82, 1.0, 1.285, 1.41, 1.455, 1.60]
Y_MOI = [0, .46, .84, 1.02, 1.338, 1.440, 1.485, 1.585]  # người thật: vai cao hơn, đầu nhỏ hơn búp bê


def ghep(k, manh, o, v, dau=.69, ngang=.90, net_={}, che=1.79, giu={}, bo={}, bung=0.0, lung=0.0):
    """Ghép các mảnh vào k. o: màu từng ô. v: nửa bề ngang tới khớp vai. che: bỏ phần da đầu cao hơn mức này vì có tóc, nón. giu: {mảnh: số tam giác}. bo: {mảnh: hàm(i) -> bỏ lưới con thứ i}."""
    M = nap()
    for ten in manh:
        g = M[ten]
        la_dau = ten in ("dau", "rau", "phu-quai-non") or ten.startswith(("mat-", "toc-", "mu-"))
        P, C, X, T, dinh, cup = [], [], [], [], 0, []
        for i, (V, C0, (_, dai, f0, so_f, _, noi)) in enumerate(zip(g.V, g.C, g.D)):
            if noi == "xa" or (ten in bo and bo[ten](i)):
                continue
            than = i in getattr(g, "than_minh", ())
            chat, F = "da-nguoi" if ten.startswith("mat-") else VAI.get(g.H[f0], "nhua"), [[j - g.D[i][0] for j in f] for f in g.F[f0:f0 + so_f]]
            V, C1, U = V.copy(), C0 * mau(o.get("mu" if ten.startswith("mu-") else g.O[f0], "#ffffff")), np.zeros((dai, 2))
            vong = 0
            if chat == "vai":
                Uc = np.concatenate([np.asarray(u) for u in g.U[f0:f0 + so_f]])
                jc = np.concatenate(F)
                U[jc[::-1]] = Uc[::-1]
                vong = np.ptp(Uc[:, 0])
            y0 = V[:, 1].copy()
            if la_dau and not than:
                V, C1 = net(V, C1, ten == "dau", **net_)
                if ten.startswith("mat-") and net_.get("mat", 1) != 1:
                    s = np.sign(V[:, 0].mean() or 1)
                    V[:, :2] = (V[:, :2] - (s * .0435, 1.622)) * net_["mat"] + (s * .0435, 1.622)
                    V[:, 2] += .0012
                if ten == "mu-luoi-trai":
                    V[:, 0] *= 1.02
                V = (V - (0, CAM, 0)) * dau + (0, Y_MOI[6], .004)
            else:
                co = np.clip((y0 - 1.37) / .08, 0, 1)[:, None]
                V[:, [0, 2]] *= 1 - co * .22 * (1 if than else .8)
                V[:, 0] *= ngang
                V[:, 2] += (bung * np.exp(-((y0 - 1.0) / .13) ** 2) + .4 * bung * np.exp(-((y0 - .84) / .10) ** 2)) * np.clip(V[:, 2] / .08, 0, 1) if ten.startswith(("ao-", "phu-")) else 0
                V[:, 1] = np.interp(y0, Y_CU, Y_MOI)
                if ten.startswith(("ao-", "quan-")):  # bóng khe dưới tay, gấu áo
                    C1 = C1 * (1 - .22 * np.exp(-((np.abs(V[:, 0]) - ngang * .18) / .03) ** 2) * (V[:, 1] > 1.0))[:, None]
                if than:
                    C1 = C1 * (1 - .30 * np.exp(-((y0 - 1.455) / .035) ** 2) * (V[:, 2] > -.02))[:, None]
            if lung:  # lưng hơi còng
                V[:, 2] += lung * np.clip((V[:, 1] - 1.05) / .4, 0, 1.4) ** 2
            if ten == "dau":
                F = [f for f in F if max(y0[f]) < (che if not than else 9) and min(y0[f]) > (1.335 if than else 0)]
            if ten.startswith("mat-") and dai == 15:  # tròng mắt là đĩa phẳng: cho mọi mặt nhìn ra trước
                F = [f if np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]])[2] > 0 else f[::-1] for f in F]
                cup.append((dinh, dinh + dai))
            if not F:
                continue
            giua = V[:, 0].mean()
            nut = ""
            if ten.startswith("tay-"):
                nut = "tay-trai" if giua > 0 else "tay-phai"
            elif ten.startswith("quan-"):
                nut = "" if abs(giua) < .02 else "chan-trai" if giua > 0 else "chan-phai"
                if nut and chat == "da-nguoi" and g.O[f0] == "da" and "quan-dui" != ten:
                    F = [f for f in F if min(y0[f]) < .15]  # cẳng chân nằm trong ống quần thì bỏ
            P.append(V), C.append(C1), X.append((nut, chat, dinh, dinh + dai, U, vong))
            T += [[f[0] + dinh, f[j] + dinh, f[j + 1] + dinh] for f in F for j in range(1, len(f) - 1)]
            dinh += dai
        P, C = np.concatenate(P), np.concatenate(C)
        if ten in giu and giu[ten] < len(T):
            quy = np.ones(dinh)
            if ten == "dau":
                y = (P[:, 1] - Y_MOI[6]) / dau + CAM
                quy += 14 * (P[:, 2] > .035) * (y < 1.68) * (np.abs(P[:, 0]) < .062)
            T = giam(P, T, giu[ten], quy)
        T = np.array(T)
        n = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]])
        N = np.zeros_like(P)
        for j in range(3):
            np.add.at(N, T[:, j], n)
        for d0, d1 in cup:  # tròng mắt nằm dưới bóng mi: nghiêng pháp tuyến xuống cho nắng khỏi loá trắng
            N[d0:d1] = (0, -.6, .8)
        for nut, chat, d0, d1, U, vong in X:
            t = T[(T[:, 0] >= d0) & (T[:, 0] < d1)]
            if not len(t):
                continue
            u = U[t - d0]  # (mặt, 3, 2); mặt vắt qua đường nối thì dời phần đầu vòng sang cuối
            if vong:
                u[:, :, 0] += vong * ((u[:, :, 0].max(1, keepdims=True) - u[:, :, 0]) > vong * .5)
            q, nguoc = np.unique(np.c_[t.ravel(), np.round(u.reshape(-1, 2), 5)], axis=0, return_inverse=True)
            j = q[:, 0].astype(int)
            f = lambda: k.luoi(chat, P[j], nguoc.reshape(-1, 3).tolist(), C[j], N[j], q[:, 1:])
            if nut:
                with k.bo_phan(nut, ((1 if "trai" in nut else -1) * (v if "tay" in nut else .085), 1.36 if "tay" in nut else .84, 0)):
                    f()
            else:
                f()
