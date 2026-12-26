"""Cây lớn làng quê Việt Nam: tre gai, phượng vĩ, cau trầu, chuối buồng, dừa, gạo, bằng lăng, thốt nốt, đa, mít, xoài, đước.

Cành mọc bằng cách "đuổi theo ánh sáng": rải điểm trong khuôn tán, cành cứ thế vươn tới điểm gần nhất, nên dáng cành như thật.
Lá là thẻ có cuống cắm vào đầu cành và gập rủ xuống, lấy hình từ chat-lieu/la-3-mau.png (vẽ bằng bang_la_3.py).
Thử một cây: CHI="tre-gai" TIA_THU=3 KHONG_BLEND=1 python cay_lon.py
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lang-mua-hoi"))
import cay_that as ct  # noqa: E402
from cay_that import *  # noqa: E402,F403
from khai import khai  # noqa: E402

bang_chat.CO_LA["la-3"] = "la-3-mau.png"
TRE_1, TRE_2, PHUONG_LA, PHUONG_HOA, DA, XOAI, BL_HOA, BL_LA, GAO, TRAU, DUOC, NOT = range(12)
CHUOI = [(0, .125, .5, .25), (.5, .125, 1, .25), (0, 0, .5, .125), (.5, 0, 1, .125)]  # nguyên, rách ít, rách nhiều, khô: u0 v0 u1 v1
LON, TRE_DUA = "cay-coi/cay-lon", "cay-coi/tre-dua-chuoi"
TIA_THU = int(os.environ.get("TIA_THU", 0))  # khi thử: TIA_THU=3 cho nhanh, bản cuối bỏ trống
g = None


def o_uv(i, m=.003):
    u, v = i % 4 / 4, 1 - (i // 4 + 1) / 4
    return u + m, v + m, u + .25 - m, v + .25 - m


def moi(ten):
    global g
    k = bat_dau(ten)
    g = ct.g
    k.bam_bui = .35
    return k


def ngau(n, s=1.0):
    return g.normal(0, s, (n, 3))


# ===== THẺ LÁ =====
def the_la(k, goc, truc, phap, dai, rong, o, c, tam, ru=.5, khuc=2, tren=.35, kep=None):
    """Loạt thẻ lá có cuống ở `goc`, mọc theo `truc`, mặt trên hướng về `phap`, rủ dần `ru` radian về phía đất.

    kep: những thẻ làm hai lớp quay lưng nhau, để nhìn từ phía nào cũng sáng (thẻ đơn nhìn từ mặt sau thì sẫm, hợp với lá phía trong).
    o: ô trong bảng lá (số hoặc mảng số). tam: tâm tán, hoặc từng tâm một; pháp tuyến toả từ đó để cả tán bắt sáng như một khối."""
    goc, n = np.atleast_2d(goc).astype(float), len(np.atleast_2d(goc))
    truc, phap = dv(np.broadcast_to(truc, (n, 3))), np.broadcast_to(phap, (n, 3))
    dai, rong, ru = (np.broadcast_to(np.asarray(x, float), (n,))[:, None] for x in (dai, rong, ru))
    b = dv(np.cross(truc, phap) + 1e-6)
    P, h, hang = goc.copy(), truc.copy(), [goc]
    for i in range(khuc):
        h = dv(h - UP * ru / khuc * (.5 if i == 0 else 1))
        P = P + h * dai / khuc
        hang.append(P)
    V = np.stack([q + b * rong * s for q in hang for s in (-.5, .5)], 1).reshape(-1, 3)
    m = 2 * (khuc + 1)
    tam = np.broadcast_to(np.asarray(tam, float), (n, 3))
    N = dv(dv(V - np.repeat(tam, m, 0)) + UP * tren)
    mat = dv(np.cross(b, truc))  # mặt thật của thẻ khi đi theo thứ tự trái, phải, lên
    ngoai = dv((goc - tam) * (1, 0, 1)) + UP * (.3 + tren)  # mặt trước quay ra ngoài và lên, về phía người nhìn
    dao = (mat * ngoai).sum(1) < 0
    mat *= np.where(dao, -1, 1)[:, None]
    N = dv(N + np.repeat(mat, m, 0) * .6)
    F = []
    for i in range(n):
        for j in range(khuc):
            q = [i * m + 2 * j, i * m + 2 * j + 1, i * m + 2 * j + 3, i * m + 2 * j + 2]
            F.append(q[::-1] if dao[i] else q)
    R = np.array([o_uv(int(x)) for x in np.broadcast_to(o, (n,))])
    lat = g.random(n) < .5
    R[lat] = R[lat][:, [2, 1, 0, 3]]
    uv = np.stack([np.stack([R[:, 2 * s], R[:, 1] + (R[:, 3] - R[:, 1]) * j / khuc], 1) for j in range(khuc + 1) for s in (0, 1)], 1).reshape(-1, 2)
    c = np.broadcast_to(np.asarray(c, float), (n, 3))
    with k.chat("la-3"), k.chi("gan"):
        k.them(V, F, np.repeat(c, m, 0), N, uv=uv)
        if kep is not None and np.any(kep):
            i = np.nonzero(np.broadcast_to(kep, (n,)))[0]
            j = (i[:, None] * m + np.arange(m)).ravel()
            F2 = [[a * m + v % m for v in F[e * khuc + q]][::-1] for a, e in enumerate(i) for q in range(khuc)]
            N2 = N[j] - np.repeat(mat[i], m, 0) * (N[j] * np.repeat(mat[i], m, 0)).sum(1, keepdims=True) * 1.2
            k.them(V[j] - np.repeat(mat[i], m, 0) * .012, F2, np.repeat(c[i], m, 0) * .92, dv(N2 + UP * .15), uv=uv[j])


def sac_la(P, tam, r, n=None, toi=.55, am=.12):
    """Màu nhân của từng thẻ: trong tán tối, ngoài và trên sáng, chỗ ngả vàng chỗ ngả xanh."""
    d = np.clip(np.linalg.norm((P - tam) / r, axis=1), 0, 1)
    cao = np.clip((P[:, 1] - tam[1]) / np.broadcast_to(r, (3,))[1] * .5 + .5, 0, 1)
    s = (toi + (1 - toi) * (.55 * d ** 1.5 + .45 * cao)) * g.uniform(.86, 1.1, len(P))
    v = g.uniform(-1, 1, len(P)) * am
    return np.clip(s[:, None] * np.stack([1 + v, 1 + 0 * v, 1 - np.abs(v) * .8], 1), 0, 1)


# ===== BẢN NHẸ =====
def xa_tan(k, P, r, c1, c2, so=700, muc=60, c3=None, phan=.5, det=(1, 1, 1)):
    """Tán ở bản nhẹ: hoà các quả cầu đặt theo chính các chùm lá, sần sùi, trên sáng dưới tối. c3: màu hoa, phủ `phan` diện tích phía trên."""
    P = np.asarray(P, float)
    chon = [int(g.integers(len(P)))]
    d = np.linalg.norm(P - P[chon[0]], axis=1)
    while len(chon) < min(muc, len(P)) and d.max() > r * .5:
        chon.append(int(np.argmax(d)))
        d = np.minimum(d, np.linalg.norm(P - P[chon[-1]], axis=1))
    B, F0 = ct._cau(2)
    V, F, n = [], [], 0
    for i in chon:
        V.append(P[i] + B * r * np.array(det) * g.uniform(.8, 1.15) * (1 + .16 * np.sin(B @ g.normal(0, 4, 3) + i))[:, None])
        F += [[a + n for a in f] for f in F0]
        n += len(B)
    me = bpy.data.meshes.new("xa")
    me.from_pydata(np.concatenate(V).tolist(), [], F)
    ob = bpy.data.objects.new("xa", me)
    bpy.context.scene.collection.objects.link(ob)
    m = ob.modifiers.new("a", "REMESH"); m.mode, m.voxel_size = "VOXEL", r / 4
    kq = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    co = sum(len(p.vertices) - 2 for p in kq.polygons)
    m = ob.modifiers.new("s", "SMOOTH"); m.factor, m.iterations = .5, 4
    m = ob.modifiers.new("b", "DECIMATE"); m.ratio = min(1, so / co)
    kq = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    V, F = np.array([p.co for p in kq.vertices]), [list(p.vertices) for p in kq.polygons]
    bpy.data.objects.remove(ob)
    lo, hi = V[:, 1].min(), V[:, 1].max()
    w = sum(np.sin(V @ g.normal(0, 1, 3) * f / r + g.uniform(0, 6)) for f in (.5, .8, 1.3, 2.1)) / 4
    s = np.clip((V[:, 1] - lo) / (hi - lo) * .75 + w * .5 + .12 + g.uniform(-.12, .12, len(V)), 0, 1)
    C = tron(c1, c2, s)
    if c3:
        q = np.clip(((V[:, 1] - lo) / (hi - lo) + w * .7 + g.uniform(-.3, .3, len(V)) - (1 - phan)) * 4, 0, 1)[:, None]
        C = C * (1 - q) + mau(c3) * q * (.6 + .5 * s)[:, None]
    with k.chi("xa"), k.chat("phang"):
        k.them(V, F, C)


def gai_xa(k, goc, truc, dai, c, rong=.22, so=400, ru=.35):
    """Lá nhọn chìa ra khỏi khối tán ở bản nhẹ, để viền tán vẫn tua tủa. Mỗi lá hai mặt."""
    i = g.permutation(len(goc))[:so]
    P, t, L = np.asarray(goc)[i], dv(np.asarray(truc))[i], np.broadcast_to(dai, (len(goc),))[i][:, None]
    b = dv(np.cross(t, UP + ngau(len(i), .5))) * L * rong
    V = np.stack([P + t * L * .35 - b, P + t * L * .35 + b, P + t * L * 1.05 - UP * L * ru], 1)
    c = np.repeat(np.broadcast_to(c, (len(goc), 3))[i], 3, 0) * np.tile([[.85], [.85], [1.15]], (len(i), 1))
    with k.chi("xa"), k.chat("phang"):
        for W, F in ((V, (0, 1, 2)), (V - UP * .01, (2, 1, 0))):
            k.them(W.reshape(-1, 3), np.arange(3 * len(i)).reshape(-1, 3)[:, F], c)


def dai_xa(k, S, ng, W, c, c2, vom=.5):
    """Dải hai mặt gập theo gân (tàu lá) ở bản nhẹ. S: các điểm sống lá, ng: hướng ngang, W: nửa bề rộng từng điểm."""
    S, W, n = np.asarray(S), np.asarray(W, float)[:, None], len(S)
    X = np.stack([S - ng * W - UP * W * vom, S, S + ng * W - UP * W * vom], 1).reshape(-1, 3)
    F = [[3 * j + m, 3 * j + m + 1, 3 * j + m + 4, 3 * j + m + 3] for j in range(n - 1) for m in (0, 1)]
    C = np.repeat(tron(c, c2, np.linspace(0, 1, n)), 3, 0) * np.tile([[1.1], [.7], [1.1]], (n, 1))
    with k.chi("xa"), k.chat("phang"):
        k.them(X, F, C)
        k.them(X - UP * .01, [f[::-1] for f in F], C * .6)


def xong3(k, ao=.6, dam=.6, che_la=.45, goc_nhon=80, **kw):
    """Như xong(), nhưng thẻ lá chỉ tối nhẹ (tia bóng khe coi thẻ là tấm đặc nên quá tay), bản nhẹ giữ đúng màu đã tô."""
    cu = k._bong

    def bong(B, C, *a):
        if TIA_THU:
            a = (*a[:5], TIA_THU, *a[6:])
        C0 = C.copy()
        ra, n, che = cu(B, C, *a)
        for bat, so_v, f0, so_f, nhe, noi in k.D:
            if noi == "xa":
                ra[bat:bat + so_v] = C0[bat:bat + so_v]
            elif so_f and k.H[f0] == "la-3":
                ra[bat:bat + so_v] = C0[bat:bat + so_v] * (1 - che_la * np.clip(che[bat:bat + so_v] * 1.2, 0, 1))[:, None]
        return ra, n, che
    k._bong = bong
    return k.xong(ao=ao, dam=dam, tia=16, goc_nhon=goc_nhon, **kw)


# ===== THÂN CÀNH =====
def ong_vong(k, P, r, C, canh=6, chat="vo-cay", xa=True, bit=True, lech=None):
    """Ống qua đúng các điểm P, mỗi vòng một bán kính một màu (để vẽ đốt tre, ngấn dừa). lech: (n, canh) hệ số bán kính."""
    P, n = np.asarray(P, float), len(P)
    r, C = np.broadcast_to(np.asarray(r, float), (n,)), np.array([mau(c) for c in C]) if not isinstance(C, np.ndarray) else C
    t = dv(np.gradient(P, axis=0))
    e = np.cross(t[0], (0, 0, 1.0) if abs(t[0][2]) < .9 else (1.0, 0, 0))
    a, V = np.arange(canh) * TAU / canh, []
    for i in range(n):
        e = dv(e - t[i] * (e @ t[i]))
        q = r[i] * (lech[i] if lech is not None else 1)
        V.append(P[i] + (np.cos(a) * q)[:, None] * e + (np.sin(a) * q)[:, None] * np.cross(t[i], e))
    V = np.concatenate(V)
    vong = lambda ds, m: [[i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j] for i in range(len(ds) - 1) for j in range(m)]
    F = vong(P, canh) + ([list(range((n - 1) * canh, n * canh))] if bit else [])
    dai, cv = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))], TAU * float(np.median(r))
    uv = np.stack([np.tile(a / TAU * cv, n), np.repeat(dai, canh)], 1)
    m = 3 if canh < 6 else max(3, canh // 2)
    hang = sorted({0, n - 1, *np.linspace(0, n - 1, max(2, min(6, n // 2 + 1))).astype(int)})
    i2 = [i * canh + j * canh // m for i in hang for j in range(m)]
    with k.chat(chat), k.chi("gan") if not xa else k.chat(chat):
        k.them(V, F, np.repeat(np.clip(C, 0, 1), canh, 0) * (g.uniform(.9, 1.1, (len(V), 1)) if chat == "vo-cay" else 1), uv=uv, vong=cv, nhe=(V[i2], vong(hang, m), i2))
    return P


def moc(than, A, buoc=.35, hut=2.5, an=.6, vong=80, nang=.0, theo=.35):
    """Cành vươn theo ánh sáng: than là các điểm thân có sẵn, A các điểm sáng trong khuôn tán. Trả về vị trí nút và nút cha."""
    P, cha = [np.array(p, float) for p in than], [-1, *range(len(than) - 1)]
    huong = [UP] + [dv(P[i] - P[i - 1]) for i in range(1, len(P))]
    A = np.asarray(A, float)
    dau = len(P) - 1 if len(P) > 1 else 0
    for lan in range(vong):
        if not len(A):
            break
        Q = np.array(P)
        D = np.linalg.norm(A[:, None] - Q[None], axis=2)
        D[:, :max(0, dau - 1)] += 50  # chỉ nảy cành từ phần trên của thân
        gan, d = D.argmin(1), D.min(1)
        trong = d < (hut if lan > 4 else 99)
        if not trong.any():
            trong = d < d.min() + .5
        them = False
        for i in np.unique(gan[trong]):
            h = dv(dv(A[trong & (gan == i)] - Q[i]).mean(0) + huong[i] * theo - UP * nang + g.normal(0, .08, 3))
            p = Q[i] + h * buoc
            if np.linalg.norm(np.array(P) - p, axis=1).min() < buoc * .35:
                continue
            P.append(p); cha.append(int(i)); huong.append(h); them = True
        Q = np.array(P)
        A = A[np.linalg.norm(A[:, None] - Q[None], axis=2).min(1) > an]
        if not them:
            A = A[g.random(len(A)) < .7]
    return np.array(P), np.array(cha)


def ve_canh(k, P, cha, r0, nho=.012, mu=2.2, c=VO, c2=None, tu=0, chat="vo-cay", canh=(9, 6, 4, 3), bo=.0, thua=1, sang=1.0):
    """Vẽ các cành từ moc(). r0: bán kính ở nút `tu` (đầu thân). Trả về bán kính từng nút, và danh sách nút ngọn."""
    n = len(P)
    con = [[] for _ in range(n)]
    for i in range(1, n):
        con[cha[i]].append(i)
    R = np.zeros(n)
    for i in range(n - 1, -1, -1):  # nút con luôn đứng sau nút cha
        R[i] = (sum(R[j] ** mu for j in con[i]) + 1.0) ** (1 / mu) if con[i] else 1.0
    R = nho + (r0 - nho) * ((R - 1) / (R[tu] - 1))
    P = P.copy()
    for _ in range(2):  # làm trơn
        Q = P.copy()
        for i in range(tu + 1, n):
            if con[i]:
                Q[i] = P[i] * .5 + P[cha[i]] * .25 + P[con[i]].mean(0) * .25
        P = Q
    goc = [(tu, None)]
    while goc:
        i, truoc = goc.pop()
        day = [truoc, i] if truoc is not None else [i]
        while con[day[-1]]:
            ds = sorted(con[day[-1]], key=lambda j: -R[j])
            goc += [(j, day[-1]) for j in ds[1:]]
            day.append(ds[0])
        if len(day) < 2:
            continue
        rr = R[day].copy()
        if truoc is not None:
            rr[0] = min(rr[0] * .8, rr[1] * 1.35)
        if rr[1:].max() < bo:
            continue
        m = canh[0] if rr.max() > r0 * .5 else canh[1] if rr.max() > r0 * .25 else canh[2] if rr.max() > r0 * .1 else canh[3]
        b = thua if m > canh[2] else thua + 1
        giu = sorted({0, 1, len(day) - 1, *range(0, len(day), b)}) if len(day) > 3 else list(range(len(day)))
        ong_vong(k, P[np.array(day)[giu]], rr[giu], tron(mau(c) * sang, mau(c2 or c) * sang, np.clip(1 - rr[giu] / r0 * 1.3, 0, 1)), m, chat, xa=rr.max() > r0 * .16)
    return P, R, [i for i in range(n) if not con[i]], con


def goc_than(k, than, r, c, c2=None, re=5, xoe=.7, cao=.10, canh=12, doan=12, phu=.05, nut=.04):
    return ong(k, c, than, r, canh, doan, c2, song=goc_re(re, xoe, cao, phu), nut=nut)


def huong_nut(P, cha):
    h = np.zeros_like(P)
    h[1:] = P[1:] - P[cha[1:]]
    h[0] = UP
    return dv(h)


# ===== 1. TRE GAI =====
def tre_gai():
    """Khóm tre như đài phun nước: thân giữa đứng cao, thân ngoài cong vồng ra, ngọn nào cũng gục xuống, lá rủ thành rèm."""
    k = moi("tre-gai")
    n, ngon, xa = 27, [], []
    for i in range(n):
        q = math.sqrt((i + .3) / n)
        a = i * 2.39996 + g.normal(0, .15)
        d = np.array([math.cos(a), 0, math.sin(a)])
        p0 = d * 1.05 * q + np.array([g.normal(0, .08), -.05, g.normal(0, .08)])
        L = g.uniform(10.0, 11.0) * (1.08 - .33 * q * q) * (1 if i % 4 else .9)
        v = np.linspace(0, 1, 60)
        th = .02 + .07 * q + (.16 + .34 * q) * v ** 1.8 + g.uniform(1.25, 1.75) * np.maximum(0, (v - .55) / .45) ** 1.7  # góc ngả so với phương đứng
        d2 = dv(d + np.array([math.cos(a + 1.6), 0, math.sin(a + 1.6)]) * g.normal(0, .35))
        S = p0 + np.r_[np.zeros((1, 3)), np.cumsum((d2 * np.sin(th)[:, None] + UP * np.cos(th)[:, None])[:-1] * L / 59, 0)]
        f = lambda s: np.stack([np.interp(s, v, S[:, j]) for j in range(3)], -1)
        # thân: mỗi đốt hai vòng sát nhau, mấu phồng và có vành phấn trắng; phần khuất trong lá thì ít đốt
        ngoai = q > .55
        mau_dot = np.arange(1, 9) / 14 if ngoai else np.zeros(0)
        s = np.sort(np.r_[0, mau_dot, mau_dot + .008, .68, .80, .91, 1]) if ngoai else np.linspace(0, 1, 7)
        ban = g.uniform(.044, .056) * (1 - .84 * s ** 1.3) + .002
        c1 = mau(("#6d8a35", "#7f9a3e", "#94984a", "#5d7d33", "#a8a058")[i % 5])
        C = np.outer(1 - .10 * s, c1) + np.outer(s * .15, mau("#c2bd62"))
        if ngoai:
            m_ = np.isin(s, mau_dot)
            ban[m_] *= 1.20
            C[m_] = c1 * .55 + mau("#cfcfae") * .28
            C[np.isin(s, mau_dot + .008)] *= .72
        ong_vong(k, f(s), ban, C, 5 if ngoai else 4, "son")
        # nhánh lá: từ mấu toả ngang rồi rủ, trên ngọn thì buông xuôi theo ngọn
        m = 40
        s = np.r_[g.uniform(.24, 1, m - 9) ** .8, np.linspace(.84, 1, 9)]
        goc, tt = f(s), dv(f(np.minimum(1, s + .02)) - f(s - .02))
        ra = dv(ngau(m) * (1, .2, 1) + d * 1.8)
        ra = dv(ra - tt * (ra * tt).sum(1, keepdims=True))
        dai = (.95 + .5 * np.sin(np.pi * np.clip(s, 0, 1) ** 1.5)) * g.uniform(.8, 1.2, m)
        truc = dv(ra * (1.0 - .35 * s[:, None]) + tt * (.25 + .7 * s[:, None]) + UP * .15)
        truc[-1] = tt[-1]
        for j in np.nonzero((np.arange(m) % 4 == 0) & (s < .6))[0]:
            ong_vong(k, [goc[j], goc[j] + truc[j] * dai[j] * .4], [.010, .004], [c1, c1], 3, "son", xa=False, bit=False)
        tam = np.array([goc[:, 0] * .4, goc[:, 1] - 1.6, goc[:, 2] * .4]).T
        sang = np.clip(.56 + .24 * q + .30 * (s - .4) + g.normal(0, .09, m), .45, 1)
        c = sang[:, None] * np.stack([1 + g.uniform(-.10, .06, m), np.ones(m), g.uniform(.75, 1, m)], 1)
        the_la(k, goc, truc, UP * .8 + ra * .8 + ngau(m, .35), dai, dai * g.uniform(.6, .75, m), np.where(s > .55, TRE_2, g.integers(0, 2, m)), c, tam, g.uniform(1.1, 1.8, m), 2, tren=.25)
        ngon += list(goc + truc * dai[:, None] * .3 - UP * .25)
        xa.append((goc, dv(truc - UP * .5), dai, c * mau("#a3b04c")))
    for i in range(16):  # cành gai chằng chịt dưới gốc
        a, h = g.uniform(0, TAU), g.uniform(.3, 1.9)
        d = np.array([math.cos(a), 0, math.sin(a)])
        e = np.array([-d[2], 0, d[0]]) * g.choice((-1, 1))
        p = d * g.uniform(.7, 1.05) + UP * h
        ong_vong(k, [p, p + d * .4 + e * .3 + UP * .15, p + d * .65 + e * .9 + UP * g.uniform(-.2, .3)], [.013, .009, .003], ["#8a8748"] * 3, 3, "son", xa=False, bit=False)
    for i in range(4):  # măng
        a = i * 1.7 + .6
        with k.tai(math.cos(a) * 1.3, -.03, math.sin(a) * 1.3, rz=.08 * math.cos(a)), k.chat("tranh"):
            b = g.uniform(.45, 1.1)
            k.tien("#8a6f45", [(0, .07), (b * .35, .066), (b * .8, .03), (b, .005)], 6)
    xa_tan(k, ngon, .5, "#38481a", "#7f9038", 800, 130, det=(.9, 1.15, .9))
    gai_xa(k, *[np.concatenate(q) for q in zip(*xa)], .16, 480, .5)
    return xong3(k, xa=2600)


# ===== 2. PHƯỢNG VĨ =====
def phuong_vi():
    k = moi("phuong-vi")
    than = [(0, -.15, 0), (.10, .8, .03), (.02, 1.6, -.05), (.12, 2.3, .02)]
    P0 = goc_than(k, than, [.34, .27, .235, .20], "#8a7d6c", "#8a7d6c", 6, .75, .09)
    n = 560
    a, q = g.uniform(0, TAU, n), np.sqrt(g.random(n))
    R = 4.7 * (1 + .10 * np.sin(a * 3 + 1) + .07 * np.sin(a * 5))
    A = np.stack([np.cos(a) * R * q + .25, 6.5 - 1.9 * q ** 2.2 - g.random(n) ** 1.6 * 1.0 + .22 * np.sin(a * 4 + q * 5), np.sin(a) * R * q], 1)
    P, cha = moc(P0[::3], A, .36, 3.2, .56, 60, nang=.05, theo=.5)
    P, r, ngon, con = ve_canh(k, P, cha, .235, .012, 2.0, "#8a7d6c", "#7a6a58", tu=len(P0[::3]) - 1, thua=2)
    h = huong_nut(P, cha)
    tam, ban = np.array([.2, 3.2, 0]), np.array([5, 3.6, 5])
    ds = [i for i in range(len(P)) if r[i] < .035 and P[i][1] > 3.6]
    ngon = set(ngon)
    G, T, N, D, W, O_, ru = [], [], [], [], [], [], []
    for i in ds:
        ra = dv((P[i] - (.2, P[i][1], 0)) + 1e-3)
        ng_ = i in ngon
        for j in range(4 if ng_ else 1):  # tàu lá kép xoè ngang thành tầng
            G.append(P[i])
            b = g.uniform(-1.5, 1.5) if ng_ else g.choice((-1, 1)) * g.uniform(.8, 1.6)
            hh = dv(h[i] * (1, .3, 1) + ra * .3)
            e = np.array([hh[0] * math.cos(b) - hh[2] * math.sin(b), 0, hh[0] * math.sin(b) + hh[2] * math.cos(b)])
            T.append(dv(e + UP * g.uniform(.0, .35))); N.append(UP + ra * .3 + g.normal(0, .22, 3)); D.append(g.uniform(.95, 1.35)); W.append(D[-1] * .95); O_.append(PHUONG_LA); ru.append(g.uniform(.4, .9))
        for j in range(5 if ng_ else 2):  # chùm hoa ngửa trên mặt tán
            if g.random() > (.95 if ng_ else .8):
                continue
            G.append(P[i] + UP * .06 + g.normal(0, .10, 3))
            b = g.normal(0, 1, 3) * (1, 0, 1)
            T.append(dv(dv(b + ra * .4) * .8 + UP * g.uniform(.35, 1.1))); N.append(UP * .75 + ra * .9 + g.normal(0, .3, 3)); D.append(g.uniform(.75, 1.1)); W.append(D[-1] * 1.0); O_.append(PHUONG_HOA); ru.append(g.uniform(.3, .8))
    G, O_ = np.array(G), np.array(O_)
    c = sac_la(G, tam, ban, toi=.6, am=.06)
    c[O_ == PHUONG_HOA] = np.clip(c[O_ == PHUONG_HOA] * 1.2, 0, 1)
    the_la(k, G, np.array(T), np.array(N), np.array(D), np.array(W), O_, c, tam - UP * 1.5, np.array(ru), tren=.6, kep=O_ == PHUONG_HOA)
    for i in list(ngon)[::9]:  # quả đậu dài lủng lẳng
        p = P[i] - UP * .1
        for j in range(2):
            d = g.normal(0, .12, 3) * (1, 0, 1)
            L = g.uniform(.45, .7)
            la(k, p + d, dv(d * 2 - UP), L, .075, "#3f2c1c", "#6a4a2a", 0, 3, long=.02, dang="dai", chat="la-xanh", len_=(1, 0, .2))
    xa_tan(k, G, .5, "#33441b", "#5b7a2c", 900, 130, "#c8391b", .72, det=(1.1, .55, 1.1))
    gai_xa(k, G, T, np.array(D), c * np.where((O_ == PHUONG_HOA)[:, None], mau("#d8431f"), mau("#6b9336")), .26, 420, .3)
    return xong3(k, xa=2700)


# ===== HỌ CAU DỪA =====
def than_ngan(k, P, r, so, c, c_seo, canh=9, phinh=.0, seo=1.07, them=None, chat="vo-cay"):
    """Thân có ngấn tàu rụng: mỗi ngấn một vành gờ sẫm (hoặc phấn sáng) rồi thắt lại. phinh: gốc loe. them: màu gốc rễ."""
    P = cong(P, 60)
    s = np.sort(np.r_[0, .012, (np.arange(1, so) / so) ** .97, (np.arange(1, so) / so) ** .97 + .16 / so, 1])
    seo_s = s[2:-1:2]
    if chat == "voi":  # vành phấn mảnh, giữa hai vành thân giữ nguyên màu
        s = np.sort(np.r_[s, seo_s[1:] - .16 / so])
    v = np.linspace(0, 1, 61)
    Q = np.stack([np.interp(s, v, P[:, j]) for j in range(3)], 1)
    ban = np.interp(s, np.linspace(0, 1, len(r)), r) * (1 + phinh * np.exp(-s * 26))
    la_seo = np.isin(s, seo_s)
    C = np.array([mau(c) * g.uniform(.88, 1.1) for _ in s])
    C[la_seo] = mau(c_seo)
    ban[la_seo] *= seo
    if them:
        C[:2] = mau(them)
    lech = 1 + g.uniform(-.03, .03, (len(s), canh))
    lech[:2] += np.maximum(0, np.cos(np.arange(canh) * TAU / canh * 4)) * .18
    ong_vong(k, Q, ban, C, canh, chat, lech=lech)
    return P


def cau_trau():
    k = moi("cau-trau")
    for cay_, (x, z, H, nga) in enumerate(((0, 0, 7.6, .10), (.95, -.55, 5.7, .28))):
        than = [(x, -.12, z), (x + nga * .2, H * .35, z), (x + nga * .5, H * .7, z + nga * .2), (x + nga, H, z + nga * .1)]
        P = than_ngan(k, than, [.105, .080, .074, .072], 26 if cay_ == 0 else 20, "#83875f", "#c9cab2", 8, .55, 1.05, "#6b5a45", "voi")
        top, t = P[-1], dv(P[-1] - P[-6])
        # bẹ cau: ống xanh bóng, phồng ở chân
        s = np.array([-.02, .06, .35, .75, 1.0])
        ong_vong(k, [top + t * v * .95 for v in s], [.076, .100, .092, .066, .030], ["#7f9a45", "#6f9440", "#5f8a38", "#7c9c48", "#93a853"], 8, "son")
        dinh = top + t * .85
        n = 9 if cay_ == 0 else 8
        for i in range(n):
            u = i / (n - 1)
            ct.tau(k, dinh + t * (.12 * u - .10), i * 2.39996 + cay_, g.uniform(1.75, 2.0) * (1 - .18 * u), .35 + 1.0 * u, 1.55 - .5 * u, 17, .62, .085, "#4c752d", "#93ae4c", 2, .022, vat=.45)
        ct.tau(k, dinh + t * .1, 1.0, 1.1, 1.5, .15, 10, .16, .05, "#7f9e42", "#b0bd62", 1, .02, xa=False)  # đọt non
        for b in range(3 if cay_ == 0 else 2):  # buồng cau: chùm nhánh rủ mang quả san sát
            a = b * 2.2 + .5 + cay_
            d = np.array([math.cos(a), 0, math.sin(a)])
            goc, chin = top - UP * .03 + d * .07, b == 0
            ong_vong(k, [goc, goc + d * .20 + UP * .04, goc + d * .34 - UP * .16], [.026, .020, .012], ["#8f9a4e"] * 3, 5, "son")
            for i in range(9):
                e = dv(ngau(1)[0] * (1, .1, 1) * .8 + d * .7)
                L = g.uniform(.42, .68)
                q = [goc + d * g.uniform(.15, .30), goc + d * .26 + e * .16 - UP * L * .35, goc + d * .28 + e * .20 - UP * L]
                ong_vong(k, q, [.008, .006, .003], ["#a3a75c"] * 3, 3, "son", xa=False, bit=False)
                for j in range(5):
                    w = .35 + .65 * j / 4
                    p = q[1] * (1 - w) + q[2] * w + ngau(1, .022)[0]
                    B = np.array([(1, 0, 0), (0, 0, 1), (-1, 0, 0), (0, 0, -1), (0, 1, 0), (0, -1, 0)], float)
                    m = mau(("#cf8a3a", "#c4953f", "#b09a44")[j % 3] if chin else ("#5f8a3a", "#79993f", "#54803a")[j % 3])
                    with k.chat("son"), k.chi("gan"):  # tám mặt, pháp tuyến tròn: nhìn vẫn ra quả
                        k.them(p + B * (.033, .044, .033), [[4, b_, a_] for a_, b_ in ((0, 1), (1, 2), (2, 3), (3, 0))] + [[5, a_, b_] for a_, b_ in ((0, 1), (1, 2), (2, 3), (3, 0))], tron(m * .8, m * 1.15, B[:, 1] * .5 + .5), B)
            with k.chi("xa"), k.chat("phang"):
                k.cau("#b98a3c" if chin else "#5f8238", *(goc + d * .28 - UP * .34), .20, .30, .20, muc=1)
        if cay_ == 0:
            tru = P
    # dây trầu quấn thân, lá hình tim áp quanh rồi xoè ra
    cao = 3.9
    f = lambda y: np.array([np.interp(y, tru[:, 1], tru[:, 0]), y, np.interp(y, tru[:, 1], tru[:, 2])])
    for b in range(4):
        a = b * TAU / 4 + g.uniform(0, 1) + np.linspace(0, 2.4, 12) * (1 if b % 2 else -1)
        y = np.linspace(-.03, cao * g.uniform(.82, 1), 12)
        ong_vong(k, [f(v) + np.array([math.cos(e), 0, math.sin(e)]) * (.098 + .12 * max(0, .25 - v)) for v, e in zip(y, a)], np.linspace(.016, .007, 12), ["#6f7a3c"] * 12, 4, "son", xa=False)
    n = 220
    for i in range(n):
        u = ((i + .5) / n) ** .92
        y, a = .12 + u * cao, i * 2.39996 + g.normal(0, .3)
        d = np.array([math.cos(a), 0, math.sin(a)])
        r = .09 + g.uniform(.03, .24) * (1.15 - .75 * u) + .12 * max(0, .3 - u)
        c = g.uniform(.72, 1.12) * (.78 + r)
        h = dv(d * g.uniform(.35, .8) - UP * g.uniform(.5, 1.0) + ngau(1, .22)[0])
        w = g.uniform(.18, .27) * (1.05 - .25 * u)
        la(k, f(y) + d * r, h, w, w * .86, mau("#3f7029") * c, mau("#7da23e") * c, .12, 2, long=.10, dang="tim", len_=dv(d + UP * .8), phap=dv(d * .8 + UP * .7))
    with k.chi("xa"), k.chat("phang"):
        for i in range(9):
            y = .25 + i * .43
            k.cau(("#47702c", "#5b8434")[i % 2], *f(y), .30 - i * .016, .32, .30 - i * .016, muc=1)
    return xong3(k, goc_nhon=50)


def la_chuoi(k, goc, a, L, rong, nang, ru, o, sang=1.0, gap=.25, lat=0.0):
    """Tàu chuối: cuống tròn rồi phiến rộng gập nhẹ theo sống, võng xuống. o: 0 nguyên, 1 rách nhiều, 2 rách ít, 3 khô."""
    h, ng = np.array([math.cos(a), 0, math.sin(a)]), np.array([-math.sin(a), 0, math.cos(a)])
    t = np.linspace(0, 1, 13)
    th = nang - ru * t ** 1.5
    S = goc + np.r_[np.zeros((1, 3)), np.cumsum((h * np.cos(th)[:, None] + UP * np.sin(th)[:, None])[:-1] * L / 12, 0)]
    c = mau("#a58a55") if o == 3 else mau("#8ea650")
    ong_vong(k, S[[0, 1, 2, 4]], [.040, .028, .022, .014], [c * sang] * 4, 5, "son", bit=False)
    v = np.linspace(.17, 1, 9)
    G = np.stack([np.interp(v, t, S[:, j]) for j in range(3)], 1)
    tt = dv(np.gradient(G, axis=0))
    ng = dv(ng + UP * lat)
    tren = dv(np.cross(ng, tt))
    tren *= np.where((tren * (UP + h * .3)).sum(1, keepdims=True) < 0, -1, 1)
    u0, v0, u1, v1 = CHUOI[o]
    e, V, N, U = .004, [], [], []
    gap = gap + .35 * np.linspace(0, 1, 9)[:, None]
    for s in (-1, 0, 1):  # hai nửa phiến xoè rủ như mái
        V.append(G + (ng * s * np.cos(gap) - tren * abs(s) * np.sin(gap) + tren * .03 * abs(s) * np.sin(np.arange(9) * 2.1 + s + a)[:, None]) * rong / 2)
        N.append(dv(tren + ng * s * .5 + UP * .25))
        U.append(np.stack([np.linspace(u0 + e, u1 - e, 9), np.full(9, (v0 + v1) / 2 + s * ((v1 - v0) / 2 - e))], 1))
    V, N, U = (np.stack(x, 1).reshape(-1, x[0].shape[-1]) for x in (V, N, U))
    F = [[3 * i + j, 3 * i + j + 1, 3 * i + j + 4, 3 * i + j + 3] for i in range(8) for j in (0, 1)]
    p = V[F[0]]
    if np.cross(p[1] - p[0], p[2] - p[0]) @ tren[0] < 0:
        F = [f[::-1] for f in F]
    s = sang * g.uniform(.93, 1.07) * (.86 + .2 * np.repeat(np.linspace(0, 1, 9), 3))[:, None]
    with k.chat("la-3"), k.chi("gan"):
        k.them(V, F, np.clip(np.ones((27, 3)) * s, 0, 1), N, uv=U)
    j = [0, 2, 4, 6, 8]
    dai_xa(k, G[j], ng, np.array([.30, .95, 1, .92, .12]) * rong / 2, mau("#8a6d42") * sang if o == 3 else mau("#557f2e") * sang, mau("#a58a55") if o == 3 else mau("#86ab42") * sang, .35)


def chuoi_buong():
    k = moi("chuoi-buong")
    cay_ = [(0, 0, 2.85, .135, 9, .04, 1.4), (-1.0, -.35, 2.1, .115, 7, .10, 3.4), (.95, -.05, 1.15, .080, 6, .10, .2), (.35, -.95, 1.75, .105, 7, .1, 5.0)]
    for q, (x, z, H, r, n, nga, ha) in enumerate(cay_):
        d = np.array([math.cos(ha), 0, math.sin(ha)])
        than = [np.array([x, -.08, z]) + UP * H * v + d * nga * H * v * v for v in np.linspace(0, 1, 6)]
        # thân giả: bẹ ôm nhau, mảng xanh mảng nâu tía
        S = cong(than, 9)
        C = [mau(("#7d8f47", "#8c9a50", "#6f8640", "#94964f")[i % 4]) * g.uniform(.9, 1.1) if i > 1 else mau("#6e5c3c") for i in range(10)]
        ong_vong(k, S, np.interp(np.linspace(0, 1, 10), [0, .06, .5, .9, 1], [r * 1.30, r * 1.12, r * .9, r * .68, r * .55]), C, 9, "son", lech=1 + .07 * np.cos(np.arange(9) * TAU / 9 * 3 + np.arange(10)[:, None] * .15))
        for i in range(5 if q < 2 else 3):  # bẹ khô, bẹ xanh lật mép ốp thân
            a, y0, y1 = i * 2.4 + q, g.uniform(0, .25), g.uniform(.45, .92)
            e = np.array([math.cos(a), 0, math.sin(a)])
            v = np.linspace(y0, y1, 5)
            p = np.stack([np.interp(v, np.linspace(0, 1, 10), S[:, j]) for j in range(3)], 1)
            c = ("#94804f", "#a08e58", "#7a8a45", "#80684a")[i % 4]
            ban = r * np.interp(v, [0, .5, 1], [1.12, .92, .68])
            ong_vong(k, p + e * (ban * .30)[:, None], ban * np.array([.78, .86, .88, .84, .35]), [c] * 5, 6, "tranh" if i % 4 in (0, 1, 3) else "son", xa=False)
        top = S[-1]
        for i in range(n):
            u = i / (n - 1)
            a = i * 2.39996 + q * 1.3
            if q == 0 and u < .75 and math.cos(a - 1.45) > .75:
                a += .85  # chừa chỗ cho buồng quả
            la_chuoi(k, top - UP * .10 * (1 - u), a, (H * .30 + 1.30) * g.uniform(.92, 1.08) * (1 - .12 * u), (.42 + H * .09), .50 + .95 * u, 1.75 - 1.05 * u + g.uniform(-.1, .2), int(g.choice((1, 2, 2, 0))) if u < .7 else 0, .82 + .22 * u, lat=g.uniform(-.25, .25))
        for i in range(3 if q < 2 else 1):  # lá khô gập sát thân
            la_chuoi(k, top - UP * (.16 + .06 * i), 3.4 + i * 1.3 + q * .4, H * .55 + .15, .34, .1, 1.75, 3, .9, .7)
        # đọt non cuốn tròn như cây nến
        ong_vong(k, [top - UP * .05, top + UP * .45 + d * .02, top + UP * (.55 + .28 * H) + d * .08], [r * .42, .040, .006], ["#a3bd58", "#b3c966", "#bfd070"], 5, "son")
    # buồng chuối: cuống vồng ra khỏi nõn rồi buông thẳng, nải xếp vòng, dưới cùng là bắp tím
    H, ha = cay_[0][2], 1.45
    d = np.array([math.cos(ha), 0, math.sin(ha)])
    top = np.array([0, H - .08, 0]) + d * .04 * H
    tim = [top - UP * .1, top + d * .22 + UP * .18, top + d * .52 - UP * .02, top + d * .58 - UP * .6, top + d * .58 - UP * 1.35, top + d * .60 - UP * 1.62]
    T = cong(tim, 14)
    ong_vong(k, T, np.interp(np.linspace(0, 1, 15), [0, .4, 1], [.042, .034, .018]), ["#8f9f4a"] * 15, 6, "son")
    f = lambda y: np.array([np.interp(-y, -T[6:, 1], T[6:, j]) for j in (0, 1, 2)])
    for h in range(8):
        y, m, L = top[1] - .28 - h * .135, 12 - h // 2, .25 - .013 * h
        p = f(y)
        a0 = ha + (h % 2) * .4 + h * .9
        c = tron("#9aae48", "#67913a", h / 7)
        for i in range(m):
            a = a0 + (i / m - .5) * TAU * .92
            for lop in range(1 if h % 2 else 2):
                if lop and i % 2:
                    continue
                e = np.array([math.cos(a + lop * .25), 0, math.sin(a + lop * .25)])
                g0 = p + e * .022 - UP * lop * .035
                l = L * g.uniform(.92, 1.06)
                q = [g0, g0 + e * l * .42 - UP * l * .10, g0 + e * l * .70 + UP * l * .18, g0 + e * l * .74 + UP * l * .60]  # quả cong ngóc lên
                m_ = c * g.uniform(.88, 1.12)
                ong_vong(k, q, [.014, .029, .027, .007], [m_ * .9, m_, m_ * 1.06, mau("#4a4a28")], 5, "son", xa=False)
        with k.chi("xa"), k.chat("phang"):
            k.tien(c * .95, [(y - .03, .05), (y + .03, .17 - .008 * h), (y + .10, .10)], 7, tam=(p[0], p[2]))
    b = T[-1]
    with k.tai(*b), k.chat("son"):
        k.tien(np.array([mau("#6a2f45")])[0], [(-.33, .004), (-.27, .036), (-.17, .070), (-.06, .066), (.02, .025)], 9)
    la(k, b - UP * .02, dv(d * .9 + UP * .15), .22, .13, "#7a3550", "#a34a50", .35, 3, long=-.12, chat="son")
    return xong3(k, goc_nhon=60, ao=.5)


def tan_dua(k, top, t, L, n, doi, dai, nang=(-.45, 1.35), rong=.055, kho=1):
    for i in range(n):
        u = i / (n - 1)
        q = i < kho
        a = i * 2.39996 + g.uniform(-.12, .12)
        ct.tau(k, top + t * (.05 + .28 * u), a, L * g.uniform(.93, 1.05) * (1 - .22 * u ** 2), nang[0] + (nang[1] - nang[0]) * u ** .75, 1.0 + .45 * (1 - u) + g.uniform(-.08, .15), doi, dai, rong,
               *(("#86683c", "#b39560") if q else ("#446527", "#93a448")), 2, .036, xa=not q, vat=.65)


def buong_dua(k, top, t, a, so, c, ban=.115, ra=.30, ha=.25):
    """Một buồng dừa: cuống võng, quả chụm lại, quả nào cũng có tai ở cuống."""
    d = np.array([math.cos(a), 0, math.sin(a)])
    ong_vong(k, [top + d * .08 + t * .05, top + d * (ra * .75) + UP * .10, top + d * ra - UP * ha * .6], [.034, .024, .014], ["#a89a50", "#b09a4c", "#a0803c"], 5, "son", xa=False)
    tam = top + d * (ra + .02) - UP * ha
    for i in range(so):
        b = i * 2.39996 + a
        p = tam + np.array([math.cos(b), 0, math.sin(b)]) * ban * (.95 if i % 4 else .25) - UP * (i - so * .3) * ban * .42
        r = ban * g.uniform(.9, 1.08)
        ct.qua(k, p, (r, r * 1.16, r), mau(c) * g.uniform(.88, 1.12), "son")
        with k.chat("son"), k.chi("gan"), k.tai(*(p + UP * r * .98)):
            k.tien("#a08a4c", [(0, r * .50), (r * .17, r * .34), (r * .26, .012)], 6)


def dua_xiem():
    """Dừa xiêm lùn: thân ngắn mập, tàu gần chạm đất, bốn năm buồng quả xanh trĩu quanh ngọn, với tay là hái được."""
    k = moi("dua-xiem")
    P = than_ngan(k, [(0, -.12, 0), (.03, .6, .02), (.10, 1.35, .03), (.20, 2.15, .02)], [.235, .19, .175, .165], 15, "#9a8d78", "#6f6252", 10, .55, 1.08, "#6b5642")
    top, t = P[-1], dv(P[-1] - P[-8])
    ong_vong(k, [top - t * .12, top + t * .08, top + t * .35, top + t * .75], [.17, .205, .15, .02], ["#7a6440", "#8a7a48", "#8f9a4c", "#a5b45c"], 8, "tranh")
    tan_dua(k, top + t * .12, t, 3.1, 21, 27, .80, (-.22, 1.38), .07)
    for i in range(5):
        buong_dua(k, top + t * .05, t, i * TAU / 5 + .5 + g.uniform(-.1, .1), (9, 7, 8, 6, 8)[i], ("#7fa040", "#8fae48", "#759a3c", "#a0b24e", "#86a644")[i], .115, .36, .20 + .06 * (i % 2))
    return xong3(k, goc_nhon=60)


def dua_cao():
    """Dừa ta bến sông: thân cao mảnh ngả ra nước rồi ngóc lên."""
    k = moi("dua-cao")
    P = than_ngan(k, [(-1.6, -.15, 0), (-1.05, 1.3, .02), (-.2, 3.6, .10), (.95, 6.4, .10), (1.75, 9.2, 0)], [.23, .165, .145, .13, .125], 34, "#9c907c", "#73675a", 9, .75, 1.08, "#6b5642")
    top, t = P[-1], dv(P[-1] - P[-5])
    ong_vong(k, [top - t * .10, top + t * .08, top + t * .35, top + t * .8], [.13, .175, .13, .02], ["#7a6440", "#8a7a48", "#8f9a4c", "#a5b45c"], 8, "tranh")
    tan_dua(k, top + t * .10, t, 3.5, 21, 28, .88, (-.55, 1.35), .075, kho=2)
    for i in range(3):
        buong_dua(k, top + t * .05, t, i * TAU / 3 + .9, (6, 5, 4)[i], ("#8f8a46", "#7f9440", "#9a7f48")[i], .118, .27, .22)
    return xong3(k, goc_nhon=60)


# ===== THỐT NỐT =====
def la_quat(k, goc, h, L, R, c, kho=False):
    """Lá quạt: cuống cứng rồi phiến tròn gập đôi nhẹ quanh sống."""
    h = dv(h)
    ng = dv(np.cross(h, UP + 1e-3))
    tren = np.cross(ng, h)
    p = goc + h * L - UP * L * .10
    ong_vong(k, [goc, goc + h * L * .5, p], [.034, .024, .018], ["#7c8a45" if not kho else "#8a7048"] * 3, 4, "son", xa=False, bit=False)
    t = dv(h * .85 - UP * (.25 if not kho else .9))
    n0 = dv(np.cross(ng, t))
    n0 *= 1 if n0 @ (tren + UP * .5) > 0 else -1
    V, N, U, (u0, v0, u1, v1) = [], [], [], o_uv(NOT)
    for y in (-1, 0, 1):
        for x in (-1, 0, 1):
            V.append(p + ng * x * R + t * y * R * (1 if y > 0 else .8) + n0 * (.30 * abs(x) - .16 * abs(y) * (1 if y > 0 else -.2)) * R)
            N.append(dv(n0 * .9 + UP * .5 + dv(goc * (1, 0, 1) * 0 + h) * .5))
            U.append((u0 + (u1 - u0) * (x + 1) / 2, v0 + (v1 - v0) * (.5 + y * (.5 if y > 0 else .4))))
    F = [[3 * i + j, 3 * i + j + 1, 3 * i + j + 4, 3 * i + j + 3] for i in (0, 1) for j in (0, 1)]
    V = np.array(V)
    if np.cross(V[1] - V[0], V[4] - V[0]) @ n0 < 0:
        F = [f[::-1] for f in F]
    C = np.tile(np.asarray(c, float), (9, 1)) * np.array([.8, .8, .8, .75, .7, .75, 1.05, 1.1, 1.05])[:, None]
    with k.chat("la-3"), k.chi("gan"):
        k.them(V, F, np.clip(C, 0, 1), N, uv=U)
    a = np.linspace(-2.5, 2.5, 11)
    X = [p] + [p + (t * math.cos(b) + ng * math.sin(b)) * R * (.98 if i % 2 == 0 else .66) + n0 * .30 * abs(math.sin(b)) * R for i, b in enumerate(a)]
    F = [[0, i, i + 1] for i in range(1, 11)]
    m = np.asarray(c, float) * mau("#7f9c48")
    with k.chi("xa"), k.chat("phang"):
        CC = np.array([m * .7] + [m * 1.15] * 11)
        k.them(np.array(X), F, CC); k.them(np.array(X) - n0 * .01, [f[::-1] for f in F], CC * .8)


def thot_not():
    k = moi("thot-not")
    P = than_ngan(k, [(0, -.15, 0), (.05, 2.2, 0), (.02, 4.8, .06), (.16, 7.6, .05)], [.29, .215, .235, .185], 30, "#6f675c", "#4a443c", 10, .55, 1.05, "#54483a")
    top = P[-1]
    ong_vong(k, [top - UP * .1, top + UP * .15, top + UP * .55, top + UP * .95], [.19, .25, .19, .03], ["#4a4034", "#5a4c38", "#6f7440", "#8f9a50"], 8, "tranh")
    n = 46
    for i in range(n):  # tán tròn như quả cầu, lá dưới gục, lá trên dựng
        u = i / (n - 1)
        a, el = i * 2.39996, -.45 + 1.80 * u + g.uniform(-.1, .1)
        h = np.array([math.cos(a) * math.cos(el), math.sin(el), math.sin(a) * math.cos(el)])
        s = (.62 + .40 * u) * g.uniform(.9, 1.1)
        la_quat(k, top + UP * (.05 + .55 * u) + h * .10, h, g.uniform(1.15, 1.55), g.uniform(.80, .95) * (1 - .15 * u), np.clip(np.array([1 + g.uniform(-.1, .1), 1, .9]) * s, 0, 1))
    for i in range(7):  # lá khô rủ thành váy
        a = i * TAU / 7 + g.uniform(-.2, .2)
        la_quat(k, top + UP * .02, (math.cos(a) * .55, -.8, math.sin(a) * .55), .75, .62, (.95, .62, .42), True)
    for i in range(3):  # quả tròn tím đen, chụm sát ngọn
        a = i * TAU / 3 + .4
        d = np.array([math.cos(a), 0, math.sin(a)])
        ong_vong(k, [top, top + d * .70 - UP * .22, top + d * .90 - UP * .85], [.035, .028, .02], ["#5d5636"] * 3, 5, "son", xa=False)
        for j in range(6):
            b = j * 2.39996 + a
            p = top + d * .90 + np.array([math.cos(b), 0, math.sin(b)]) * .11 - UP * (.50 + j * .085)
            ct.qua(k, p, .105, mau("#4a3038") * g.uniform(.85, 1.2), "son")
            with k.chat("son"), k.chi("gan"), k.tai(*(p + UP * .086)):
                k.tien("#8a7f42", [(0, .055), (.022, .035), (.035, .006)], 6)
    return xong3(k, goc_nhon=60)


BO = {"tre-gai": (tre_gai, TRE_DUA), "phuong-vi": (phuong_vi, LON), "cau-trau": (cau_trau, TRE_DUA), "chuoi-buong": (chuoi_buong, TRE_DUA),
      "dua-xiem": (dua_xiem, TRE_DUA), "dua-cao": (dua_cao, TRE_DUA), "thot-not": (thot_not, TRE_DUA)}
if __name__ == "__main__":
    don_canh()
    chi = os.environ.get("CHI", "").split()
    for ten, (f, cho) in BO.items():
        if not chi or ten in chi:
            khai("cay-moi", ten, cho)
            f()
    xuat("cay-moi")
