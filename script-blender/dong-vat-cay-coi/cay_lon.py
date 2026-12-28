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


# ===== CÂY TÁN RỘNG =====
def khuon(tam, ban, n, day=-.45, mui=.12, dac=2.4):
    """Điểm sáng trong khuôn tán hình bầu, mặt ngoài nhiều múi lồi lõm. day: cắt bỏ phần dưới (theo bán kính đứng)."""
    d = dv(ngau(n * 2))
    d = d[d[:, 1] > day][:n]
    q = 1 + mui * (np.sin(d @ g.normal(0, 4.5, 3) + 1) + np.sin(d @ g.normal(0, 4.5, 3) + 3))
    return np.asarray(tam) + d * np.asarray(ban) * (g.random(len(d)) ** (1 / dac) * q)[:, None]


def phu_la(k, P, cha, r, ngon, tam, ban, loai, nt=4, ng=1, day=.035, dai=(.8, 1.1), rong=.95, ru=(.3, .9), len_=.3, toa=.8, toi=.5, am=.12, sang=1.0, kep=.25, tren=.35, tu=1.5):
    """Phủ thẻ lá lên các cành nhỏ: nt thẻ mỗi ngọn, ng thẻ mỗi nút giữa cành."""
    h, ngon, tam, ban = huong_nut(P, cha), set(ngon), np.asarray(tam, float), np.asarray(ban, float)
    G, T, N = [], [], []
    for i in [i for i in range(len(P)) if r[i] < day and P[i][1] > tu]:
        ra = dv((P[i] - tam) / ban + 1e-3)
        for j in range(nt if i in ngon else ng):
            G.append(P[i] + ngau(1, .05)[0])
            T.append(dv(h[i] * .5 + ra * .7 + ngau(1, toa)[0] * (1, .7, 1) + UP * len_))
            N.append(ra * .9 + UP * .6 + ngau(1, .3)[0])
    G, T, N = np.array(G), np.array(T), np.array(N)
    D, n = g.uniform(*dai, len(G)), len(G)
    c = np.clip(sac_la(G, tam, ban, toi=toi, am=am) * sang, 0, 1)
    ngoai = np.linalg.norm((G - tam) / ban, axis=1)
    the_la(k, G, T, N, D, D * rong, np.asarray(loai)[g.integers(0, len(loai), n)] if np.ndim(loai) else loai, c, tam - UP * ban[1] * .4, g.uniform(*ru, n), tren=tren, kep=(ngoai > .75) & (g.random(n) < kep))
    return G, T, D, c


def hoa_noi(k, P, H, r, c, nhi="#f0c05a"):
    """Hoa năm cánh dày khum như chén (hoa gạo), mười lăm tam giác một bông, tất cả trong một lưới."""
    n, H = len(P), dv(H)
    u = dv(np.cross(H, ngau(n)))
    v, V, F, C, N = np.cross(H, u), [], [], [], []
    for i in range(n):
        R, m = r * g.uniform(.85, 1.15), mau(c[i % len(c)]) * g.uniform(.88, 1.12)
        for j in range(5):
            a, o = j * TAU / 5, len(V)
            d, e = u[i] * math.cos(a) + v[i] * math.sin(a), v[i] * math.cos(a) - u[i] * math.sin(a)
            V += [P[i], P[i] + d * R * .62 + H[i] * R * .30 + e * R * .36, P[i] + d * R * 1.12 + H[i] * R * .62, P[i] + d * R * .62 + H[i] * R * .30 - e * R * .36]
            C += [m * .55, m * .95, m * 1.12, m * .95]
            N += [H[i] + d * .3] * 4
            F += [[o, o + 1, o + 2], [o, o + 2, o + 3]]
        o = len(V)
        V += [P[i] + H[i] * R * .72, *(P[i] + (u[i] * math.cos(b) + v[i] * math.sin(b)) * R * .22 + H[i] * R * .12 for b in (0, 2.1, 4.2))]
        C += [mau(nhi)] + [m * .7] * 3
        N += [H[i]] * 4
        F += [[o, o + 1, o + 2], [o, o + 2, o + 3], [o, o + 3, o + 1]]
    with k.chat("la-xanh"), k.chi("gan"):
        k.them(np.array(V), F, np.clip(np.array(C), 0, 1), dv(np.array(N)), uv=np.tile([(.2, .2), (.4, .2), (.3, .4), (.2, .4)], (len(V) // 4, 1)) / k.S)


# ===== CÂY GẠO =====
def hoa_gao():
    """Cây gạo đầu làng tháng ba: thân thẳng tắp, cành ngang từng tầng, trụi lá, đỏ rực hoa."""
    k = moi("hoa-gao")
    H = 10.4
    P0 = goc_than(k, [(0, -.2, 0), (.05, 2.5, .04), (-.05, 5.6, .02), (.05, 8.4, -.03), (0, H, 0)], [.42, .32, .25, .13, .035], "#8d857a", "#a0988a", 6, 1.0, .055, 12, 15, .05, .04)
    f = lambda y: np.array([np.interp(y, P0[:, 1], P0[:, j]) for j in range(3)])
    cb, cn = "#968e82", "#8a7d6c"
    hoa, huong, the, tt = [], [], [], []

    def canh(goc, d, L, r, cap, ngoc):
        e = dv(np.cross(d, UP)) * g.choice((-1, 1))
        v = np.linspace(0, 1, 6 if cap == 0 else 4)
        S = goc + np.outer(v * L, d) + np.outer(np.sin(v * np.pi) * L * .07, e) + np.outer((-.05 * np.sin(v * np.pi) + ngoc * v ** 2.4) * L, UP) + np.r_[np.zeros((1, 3)), ngau(len(v) - 1, .035 * L ** .5)]
        S = cong(S, 6 if cap == 0 else 3)
        if cap < 2 or g.random() < .3:  # cành con phần lớn đã có trong thẻ ảnh
            S2 = S if cap == 0 else S[[0, -1]] if cap == 2 else S[[0, len(S) // 2, -1]]
            ong_vong(k, S2, r * (1 - .80 * np.linspace(0, 1, len(S2)) ** .9), [cb if cap == 0 else cn] * len(S2), (6, 3, 3)[cap], xa=cap == 0)
        t = dv(np.gradient(S, axis=0))
        q = lambda u: np.array([np.interp(u, np.linspace(0, 1, len(S)), S[:, j]) for j in range(3)])
        if cap < 2:
            n = max(3, int(L * 2.0)) if cap == 0 else 3
            for i in range(n):
                u = .30 + .64 * i / (n - 1) if cap == 0 else .35 + .5 * i / (n - 1)
                b = (1 if i % 2 else -1) * g.uniform(.65, 1.05)
                w = t[min(len(t) - 1, int(u * len(t)))]
                x = np.array([w[0] * math.cos(b) - w[2] * math.sin(b), w[1] + g.uniform(.05, .45), w[0] * math.sin(b) + w[2] * math.cos(b)])
                canh(q(u), dv(x), L * (1.05 - .55 * u) * (.42 if cap == 0 else .5) * g.uniform(.8, 1.15), r * (1 - .7 * u) * .55, cap + 1, .18)
        for u in ((.55, .72, .88, 1.0) if cap else (.62, .8, .92, 1.0)):
            if g.random() < (.95 if u == 1 else .62):
                w = t[min(len(t) - 1, int(u * len(t)))]
                hh = dv(UP * g.uniform(.5, 1.3) + w * .5 + ngau(1, .4)[0])
                hoa.append(q(u) + hh * .05); huong.append(hh)
        if cap:
            the.append(q(.55)); tt.append(dv(t[-1] + UP * .25))
    tang = 7
    for i in range(tang):
        u = i / (tang - 1)
        y = 4.3 + (H - .75 - 4.3) * u ** .92
        for d in ct.goc_xoe(5 if i < 5 else 4, i * .68, .18):
            canh(f(y + g.uniform(-.10, .10)), dv(d + UP * (.10 + .55 * u ** 1.5)), (4.1 * (1 - u) ** .75 + .95) * g.uniform(.85, 1.1), .105 * (1 - .62 * u), 0, .10 + .12 * u)
    hoa.append(P0[-1] + UP * .03); huong.append(UP)
    hoa, huong, the, tt = (np.array(x) for x in (hoa, huong, the, tt))
    tam = np.array([0, 6.0, 0])
    it = g.permutation(len(hoa))[:80]  # hoa khối chỉ điểm xuyết, còn lại là thẻ ảnh
    hoa_noi(k, hoa[it], huong[it], .175, ("#d43a22", "#c62e1c", "#df4c2a", "#cc3320"))
    chon = g.permutation(len(the))[:330]
    D = g.uniform(.95, 1.3, len(chon))
    c = np.clip(g.uniform(.85, 1.1, (len(chon), 1)) * np.ones(3), 0, 1)
    the_la(k, the[chon], tt[chon], UP * .6 + (the[chon] - tam) * .2 + ngau(len(chon), .5), D, D, GAO, c, tam - UP * 2, .1, 1, tren=.6, kep=np.ones(len(chon), bool))
    for i in range(40):  # gai trên thân
        a, y = i * 2.4, .7 + i * .09
        d = np.array([math.cos(a), 0, math.sin(a)])
        r = np.interp(y, [0, 2.5, 5.6], [.44, .33, .25])
        with k.chat("vo-cay"), k.chi("gan"):
            p = f(y) + d * r * .92
            e = np.cross(d, UP)
            k.them(np.array([p + UP * .035, p - UP * .035 + e * .035, p - UP * .035 - e * .035, p + d * .075]), [[0, 1, 3], [1, 2, 3], [2, 0, 3]], "#7a7064", uv=np.zeros((4, 2)))
    B = np.array([(1, 0, 0), (0, 0, 1), (-1, 0, 0), (0, 0, -1), (0, .8, 0), (0, -.6, 0)], float)
    F = [[4, 1, 0], [4, 2, 1], [4, 3, 2], [4, 0, 3], [5, 0, 1], [5, 1, 2], [5, 2, 3], [5, 3, 0]]
    with k.chi("xa"), k.chat("phang"):
        for p in hoa[g.permutation(len(hoa))[:230]]:
            k.them(B * g.uniform(.17, .28) + p, F, tron(mau("#a82a1a"), mau("#dd4527"), B[:, 1] + .3))
    return xong3(k, xa=2900)


# ===== BẰNG LĂNG =====
def bang_lang():
    k = moi("bang-lang")
    P0 = goc_than(k, [(0, -.15, 0), (.06, .9, .02), (-.03, 1.7, .05), (.05, 2.35, .02)], [.25, .19, .175, .15], "#a3937c", "#96866f", 5, .7, .08, 10, 9, .06, .03)
    tam, ban = np.array([.05, 4.75, 0]), np.array([2.75, 2.75, 2.75])
    P, cha = moc(P0[::3], khuon(tam, ban, 520, -.62), .34, 3.0, .52, 60, nang=-.05, theo=.5)
    P, r, ngon, con = ve_canh(k, P, cha, .165, .011, 2.0, "#97876f", "#7d6c56", tu=len(P0[::3]) - 1, thua=2)
    G, T, D, c = phu_la(k, P, cha, r, ngon, tam, ban, BL_LA, 3, 1, .034, (.75, 1.0), .95, (.5, 1.1), .1, .8, .55, .10, 1.0, .3)
    # chuỳ hoa tím dựng đứng khắp mặt ngoài tán
    q = (P - tam) / ban
    ds = [i for i in ngon if np.linalg.norm(q[i]) > .62 and q[i][1] > -.45]
    H, HT, HN = [], [], []
    for i in ds:
        ra = dv(q[i])
        for j in range(3 if q[i][1] > -.1 else 2):
            H.append(P[i] + ra * .10 + ngau(1, .13)[0]); HT.append(dv(UP * 1.0 + ra * .85 + ngau(1, .28)[0])); HN.append(ra + UP * .15 + ngau(1, .2)[0])
    H, HT, n = np.array(H), np.array(HT), len(H)
    HD = g.uniform(.72, 1.0, n)
    s = np.clip(.72 + .35 * (H[:, 1] - 2.8) / 4.5 + g.normal(0, .07, n), .6, 1.1)
    the_la(k, H, HT, np.array(HN), HD, HD * .92, BL_HOA, np.clip(np.stack([s * g.uniform(.92, 1.08, n), s * .97, s], 1), 0, 1), tam - UP, .25, 2, tren=.5, kep=np.arange(n) % 2 == 0)
    xa_tan(k, np.r_[G, H], .46, "#3d5424", "#769a3c", 900, 120, "#a35fc0", .66)
    gai_xa(k, np.r_[G, H], np.r_[T, HT], np.r_[D, HD] * .9, np.r_[c * mau("#6f9438"), np.tile(mau("#a862c4"), (n, 1))], .26, 420, .1)
    return xong3(k, xa=2600)


# ===== ĐA LÀNG =====
def cay_da_lang():
    """Cây đa đầu làng: gốc nhiều thân dính nhau, tán rộng gấp đôi cao, rễ buông từ cành, có rễ đã chạm đất thành cột."""
    k = moi("cay-da-lang")
    v1, v2 = "#7f766a", "#6e6458"
    P0 = goc_than(k, [(0, -.25, 0), (.05, 1.2, 0), (-.08, 2.4, .08), (.05, 3.3, .0)], [.85, .62, .56, .50], v1, v1, 7, .95, .12, 16, 11, .12, .05)
    for i, a in enumerate(np.arange(8) * TAU / 8 + .2):  # rễ cũ bện quanh thân
        d, e = np.array([math.cos(a), 0, math.sin(a)]), np.array([math.cos(a + .7), 0, math.sin(a + .7)])
        x = g.uniform(.9, 1.5)
        ong(k, v2 if i % 2 else v1, [d * x - UP * .2, d * .82 + UP * .55, (d + e * .3) * .52 + UP * 1.7, e * .48 + UP * 3.2], [.17, .15, .12, .08], 6, 7, nut=.06)
    ct.re_noi(k, .75, 1.9, 7, v1, .42)
    tam, ban = np.array([0, 6.3, 0]), np.array([6.6, 3.3, 6.2])
    P, cha = moc(P0[::3], khuon(tam, ban, 760, -.30, .10, 2.8), .50, 4.5, .80, 70, nang=.03, theo=.45)
    tu = len(P0[::3]) - 1
    P, r, ngon, con = ve_canh(k, P, cha, .50, .016, 2.0, v1, v2, tu=tu, canh=(9, 6, 4, 3), thua=2)
    G, T, D, c = phu_la(k, P, cha, r, ngon, tam, ban, DA, 4, 1, .05, (1.05, 1.45), .95, (.3, .9), .25, .8, .5, .09, 1.0, .25, tu=3)
    # rễ buông
    ung = [i for i in range(tu + 2, len(P)) if .05 < r[i] < .26 and 1.3 < math.hypot(P[i][0], P[i][2]) < 5 and P[i][1] > 3]
    ung = [ung[i] for i in g.permutation(len(ung))]
    cot, xa_ = [], lambda p, ds, m: all(math.hypot(p[0] - q[0], p[2] - q[2]) > m for q in ds)
    for i in ung:  # rễ chạm đất thành cột
        if len(cot) < 7 and xa_(P[i], cot, 1.7) and math.hypot(P[i][0], P[i][2]) > 1.9:
            p, l = P[i], ngau(1, .16)[0]
            cot.append(p)
            b = g.uniform(.07, .12)
            ong(k, v1, [p, p * (1, .62, 1) + l, p * (1, .25, 1) + l * .6, p * (1, 0, 1) - UP * .15], [b * .6, b * .75, b * .95, b * 1.7], 7, 7, v2, nut=.08)
            for j in range(2):
                e = ngau(1, .22)[0] * (1, 0, 1)
                ong_vong(k, [p + e * .3, p * (1, .5, 1) + l + e * .35, p * (1, 0, 1) + e * 1.3 - UP * .08], [.022, .024, .035], [v2] * 3, 4, xa=False)
    dem = 0
    for i in ung:  # chùm rễ con lơ lửng
        if dem > 24:
            break
        if not xa_(P[i], cot, .5):
            continue
        dem += 1
        for j in range(g.integers(3, 6)):
            p = P[i] + ngau(1, .16)[0] * (1, 0, 1)
            L = min(p[1] - .5, g.uniform(1.0, 3.2))
            e = ngau(1, .09)[0] * (1, 0, 1)
            ong_vong(k, [p, p - UP * L * .5 + e, p - UP * L + e * .6], [.017, .013, .004], ["#8a7c68", "#7d6a54", "#94714f"], 3, xa=j == 0)
    xa_tan(k, G, .72, "#2f4720", "#6a8f3a", 1100, 150)
    gai_xa(k, G, T, D, c * mau("#65893a"), .28, 420, .15)
    return xong3(k, xa=3200, ao=.9)


# ===== MÍT =====
def qua_mit(k, p, d, r, L, c):
    """Quả mít: bầu dài gai u sần, cuống to cụt."""
    t = dv(np.array([d[0] * .22, -1.0, d[2] * .22]))
    e = dv(np.cross(t, (0, 0, 1.0)))
    f_, V, C, a = np.cross(t, e), [], [], np.arange(9) * TAU / 9
    v, w = np.array([.0, .10, .28, .5, .72, .90, 1.0]), np.array([.22, .66, .94, 1.0, .92, .60, .10])
    m = mau(c) * g.uniform(.9, 1.1)
    for i, (x, b) in enumerate(zip(v, w)):
        go = 1 + .085 * np.where((np.arange(9) + i) % 2, 1, -1)
        V.append(p + t * L * x + (np.cos(a) * go * b * r)[:, None] * e + (np.sin(a) * go * b * r)[:, None] * f_)
        C.append(np.outer(np.where((np.arange(9) + i) % 2, 1.15, .78), m))
    F = [[i * 9 + j, i * 9 + (j + 1) % 9, (i + 1) * 9 + (j + 1) % 9, (i + 1) * 9 + j] for i in range(6) for j in range(9)]
    F = [x for q in F for x in ([q[0], q[1], q[2]], [q[0], q[2], q[3]])] + [list(range(54, 63))]
    V = np.concatenate(V)
    if np.cross(V[1] - V[0], V[10] - V[0]) @ (V[0] - p - t * .01) < 0:
        F = [x[::-1] for x in F]
    with k.chat("son"), k.chi("gan"):
        k.them(V, F, np.clip(np.concatenate(C), 0, 1))
    ong_vong(k, [p - d * .16 + UP * .12, p - d * .03 + UP * .09, p + t * .03], [.026, .024, .032], ["#6f7a42"] * 3, 5, "son", xa=False)
    with k.chi("xa"), k.chat("phang"):
        k.cau(m, *(p + t * L * .5), r * .95, L * .52, r * .95, muc=1)


def mit():
    k = moi("mit")
    than = [(0, -.15, 0), (.05, .9, .03), (-.02, 1.9, .05), (.04, 2.7, 0), (.0, 3.5, 0)]
    P0 = goc_than(k, than, [.30, .235, .215, .19, .15], "#7d6d59", "#75644f", 5, .6, .07, 11, 12, .05, .04)
    tam, ban = np.array([0, 5.0, 0]), np.array([2.7, 3.0, 2.7])
    P, cha = moc(P0[::2], khuon(tam, ban, 520, -.72, .10), .36, 3.0, .54, 60, nang=-.05, theo=.5)
    tu = len(P0[::2]) - 1
    P, r, ngon, con = ve_canh(k, P, cha, .16, .012, 2.0, "#75644f", "#6a5844", tu=tu, thua=2)
    G, T, D, c = phu_la(k, P, cha, r, ngon, tam, ban, DA, 4, 1, .034, (.75, 1.05), .95, (.4, 1.0), .15, .8, .48, .07, .97, .25, tu=2.3)
    f = lambda y: np.array([np.interp(y, P0[:, 1], P0[:, j]) for j in range(3)])
    # quả bám thân từ gần gốc lên chạc, to nhỏ chen nhau
    for i, (y, a, L) in enumerate(((.95, 1.2, .50), (1.0, 3.6, .42), (1.35, 5.3, .46), (1.62, .5, .52), (1.70, 2.2, .40), (1.95, 3.9, .50), (2.15, 5.8, .36), (2.30, 1.35, .47), (2.45, 2.9, .44), (2.65, 4.8, .46), (2.85, .35, .34), (1.30, 2.5, .24), (2.0, 1.6, .22))):
        d = np.array([math.cos(a), 0, math.sin(a)])
        b = np.interp(y, [0, .9, 1.9, 2.7], [.32, .235, .215, .19])
        qua_mit(k, f(y) + d * (b + L * .30), d, L * .31, L, ("#9aa045", "#8a9a40", "#a89c48", "#7f9440")[i % 4])
    lon = [i for i in range(tu + 2, len(P)) if .05 < r[i] < .12 and P[i][1] < 4.6]
    for i in lon[::max(1, len(lon) // 5)][:5]:
        d = dv(P[i] * (1, 0, 1))
        qua_mit(k, P[i] - UP * (r[i] + .10), d * .5, .115, .36, "#93a044")
    xa_tan(k, G, .48, "#2c4420", "#5f8636", 900, 120)
    gai_xa(k, G, T, D, c * mau("#5c8036"), .28, 380, .15)
    return xong3(k, xa=2700)


# ===== XOÀI =====
def xoai():
    k = moi("xoai")
    P0 = goc_than(k, [(0, -.15, 0), (-.08, .7, .03), (.05, 1.4, 0), (.02, 1.95, .04)], [.36, .29, .27, .25], "#6f6152", "#6f6152", 6, .6, .09, 11, 9, .06, .05)
    tam, ban = np.array([0, 4.0, 0]), np.array([4.1, 2.75, 4.0])
    P, cha = moc(P0[::3], khuon(tam, ban, 620, -.50, .12), .42, 3.6, .66, 60, nang=.0, theo=.4)
    P, r, ngon, con = ve_canh(k, P, cha, .28, .013, 2.0, "#6f6152", "#5f5142", tu=len(P0[::3]) - 1, thua=2)
    G, T, D, c = phu_la(k, P, cha, r, ngon, tam, ban, XOAI, 4, 1, .038, (.95, 1.3), 1.0, (.6, 1.3), .1, .8, .5, .10, 1.0, .25, tu=1.6)
    # lá non đỏ tía ở vài đầu cành
    q = (P - tam) / ban
    ngoai = [i for i in ngon if np.linalg.norm(q[i]) > .75 and q[i][1] > -.1]
    G2 = np.array([P[i] + dv(q[i]) * .12 for i in ngoai[::6]])
    if len(G2):
        the_la(k, G2, dv(G2 - tam + UP), G2 - tam + UP, .7, .7, XOAI, np.tile((1.0, .72, .55), (len(G2), 1)), tam, .8, 2, kep=np.ones(len(G2), bool))
    # quả lủng lẳng trên cuống dài, quanh mép tán
    ha = [i for i in ngon if np.linalg.norm(q[i] * (1, .8, 1)) > .72 and q[i][1] < .55]
    for i in [ha[j] for j in g.permutation(len(ha))[:30]]:
        ra = dv(q[i] * (1, .2, 1))
        g0 = P[i] + ra * .28
        L = g.uniform(.30, .55)
        for j in range(int(g.integers(1, 4))):
            p = g0 + ra * .10 + ngau(1, .07)[0] - UP * (L + j * .06)
            ong_vong(k, [g0, p], [.008, .006], ["#8a8a4a"] * 2, 3, "son", xa=False, bit=False)
            m = mau(("#8fae48", "#a9b04a", "#d0a83f", "#83a344")[int(g.integers(4))])
            b, v = g.uniform(0, TAU), np.array([0, .12, .4, .75, 1.0])
            S = p + np.outer(-v * .24, UP) + np.outer(np.sin(v * 3) * .022, (math.cos(b), 0, math.sin(b)))
            ong_vong(k, S, [.016, .050, .068, .050, .012], [m * .9, m, m * 1.05, m, m * .85], 6, "son", xa=False)
            with k.chi("xa"), k.chat("phang"):
                k.them(np.array([(1, 0, 0), (0, 0, 1), (-1, 0, 0), (0, 0, -1), (0, 1.6, 0), (0, -1.6, 0)]) * .08 + p - UP * .12, [[4, 1, 0], [4, 2, 1], [4, 3, 2], [4, 0, 3], [5, 0, 1], [5, 1, 2], [5, 2, 3], [5, 3, 0]], m)
    xa_tan(k, G, .58, "#2d4720", "#648b38", 950, 130)
    gai_xa(k, G, T, D, c * mau("#5e8338"), .24, 380, .3)
    return xong3(k, xa=2700)


# ===== ĐƯỚC =====
def duoc():
    """Đước rừng ngập mặn: thân đứng trên bộ rễ chống như nơm úp, trái dài lủng lẳng."""
    k = moi("duoc")
    v1, v2 = "#7d6a58", "#8f7c68"
    P0 = goc_than(k, [(0, .55, 0), (.03, 1.6, .02), (-.05, 3.0, .03), (.04, 4.3, 0)], [.085, .165, .145, .115], v1, v2, 5, .0, .1, 9, 10, .04, .04)
    n = 22
    for i in range(n):  # rễ chống: vọt ngang khỏi thân rồi cong cắm xuống bùn, có rễ chia đôi
        u = i / (n - 1)
        a, y, R = i * 2.39996 + g.uniform(-.2, .2), .75 + 1.55 * u, (.50 + 1.35 * u) * g.uniform(.85, 1.12)
        d = np.array([math.cos(a), 0, math.sin(a)])
        e = np.array([-d[2], 0, d[0]]) * g.uniform(-.25, .25)
        b = .046 * g.uniform(.85, 1.15)
        S = [UP * y, d * R * .42 + UP * y * 1.00 + e * .3, d * R * .82 + UP * y * .58 + e * .8, d * R + e - UP * .2]
        q = ong(k, "#80705c", S, [b * 1.1, b, b * .9, b * .85], 5, 7, "#6a5c44", nut=.05)
        if i % 2:
            a2 = a + g.choice((-1, 1)) * .55
            d2 = np.array([math.cos(a2), 0, math.sin(a2)])
            ong(k, "#7a6a56", [q[3], q[3] + (d2 * .30 - UP * .10) * R * .6, d2 * R * 1.12 - UP * .2], [b * .8, b * .7, b * .6], 4, 5, "#64563f", nut=.05)
    tam, ban = np.array([0, 5.9, 0]), np.array([2.2, 2.3, 2.2])
    P, cha = moc(P0[::3], khuon(tam, ban, 420, -.70, .14), .34, 3.0, .50, 60, nang=-.08, theo=.5)
    P, r, ngon, con = ve_canh(k, P, cha, .125, .011, 2.0, v2, "#7d6c58", tu=len(P0[::3]) - 1, thua=2)
    G, T, D, c = phu_la(k, P, cha, r, ngon, tam, ban, DUOC, 4, 1, .030, (.70, .95), 1.0, (.0, .5), .5, .7, .55, .10, 1.05, .25, tu=2.5)
    q = (P - tam) / ban
    ha = [i for i in ngon if np.linalg.norm(q[i]) > .5]
    for i in [ha[j] for j in g.permutation(len(ha))[:34]]:  # trụ mầm như chiếc đũa xanh, đầu nâu
        p = P[i] + dv(q[i] * (1, .1, 1)) * .22 + ngau(1, .05)[0]
        L = g.uniform(.34, .5)
        ong_vong(k, [p, p - UP * .06, p - UP * .09, p - UP * L * .75, p - UP * L], [.012, .026, .014, .019, .004], ["#7a5a3a", "#8a6a40", "#6f9440", "#7fa044", "#8a7a3c"], 4, "son", xa=False)
    xa_tan(k, G, .42, "#3a5424", "#7c9a40", 800, 110)
    gai_xa(k, G, T, D, c * mau("#76963e"), .28, 360, .0)
    return xong3(k, xa=2700)


BO = {"tre-gai": (tre_gai, TRE_DUA), "phuong-vi": (phuong_vi, LON), "cau-trau": (cau_trau, TRE_DUA), "chuoi-buong": (chuoi_buong, TRE_DUA),
      "dua-xiem": (dua_xiem, TRE_DUA), "dua-cao": (dua_cao, TRE_DUA), "thot-not": (thot_not, TRE_DUA), "hoa-gao": (hoa_gao, LON), "bang-lang": (bang_lang, LON),
      "cay-da-lang": (cay_da_lang, LON), "mit": (mit, LON), "xoai": (xoai, LON), "duoc": (duoc, LON)}
if __name__ == "__main__":
    don_canh()
    chi = os.environ.get("CHI", "").split()
    for ten, (f, cho) in BO.items():
        if not chi or ten in chi:
            khai("cay-moi", ten, cho)
            f()
    xuat("cay-moi")
