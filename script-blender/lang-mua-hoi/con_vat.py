"""Đồ nghề dựng con vật bán tả thực: thân bốn chân, đầu, chân có khớp, tai, đuôi, mắt ướt, lông vũ từng lớp.

Dùng cho chó, mèo, trâu, gà... trong do_vat.py; ngựa, voi, thỏ, tuần lộc cứ thay số liệu.
Hệ toạ độ như thu_vien: mặt con vật nhìn về +z, x là ngang, mặt phẳng x = 0 cắt đôi con vật.

Cách làm một con thú (xem mẫu `cho` trong do_vat.py):
    than = loft([(y, z, rong, lung, bung), ...])      # thân tới cổ, đi từ mông ra trước; mỗi dòng là một mặt cắt
    dau  = loft([(y, z, rong, tren, duoi), ...])      # từ gáy ra mũi
    ds   = [than, dau, *doi(bau((x, y, z), (rx, ry, rz)))]   # bắp đùi, bả vai: hai bên đối xứng
    hoa(k, ds, luoi=.01, tg=3000, truc=[(y, z), ...],        # hoà các khối thành một tấm da liền, đủ số tam giác tg
        tao=[((x, y, z), r, cao)],                           # nặn thêm: cao > 0 là gồ (xương, cơ), < 0 là lõm (hốc mắt, lỗ mũi)
        to=lambda V: to_mau(V, "#c9a070", [((x, y, z), (rx, ry, rz), "#ffffff", .3)]))   # tô mảng màu, mép mềm .3
    mat(k, ...); tai(k, ...); duoi_long(k, ...); rau(k, ...)
    chân rời: k = Khoi("..-chan"), khớp ở (0, 0, 0), dùng chan(...) rồi ban_chan(...) / mong_che(...) / mong_ngua(...)
`with k.chat("long"):` hay "da-thu", và `with k.o("long"):` (ô game nhuộm màu lông) do nơi gọi đặt.
Con chim: thân cũng bằng hoa(..), chất liệu "vay" cỡ nhỏ trông ra lông tơ xếp lớp; cánh và đuôi bằng long_vu(...) trên một mặt cong.
"""
from nhe import *


def noi_suy(P, dot):
    """Đường cong mượt (Catmull-Rom) qua các dòng số liệu; chèn `dot` khoảng giữa hai dòng."""
    P = np.asarray(P, float)
    if dot <= 1 or len(P) < 3:
        return P
    m = np.gradient(P, axis=0)
    ra = []
    for i in range(len(P) - 1):
        t = np.arange(dot)[:, None] / dot
        ra.append((2 * t ** 3 - 3 * t ** 2 + 1) * P[i] + (t ** 3 - 2 * t ** 2 + t) * m[i] + (3 * t ** 2 - 2 * t ** 3) * P[i + 1] + (t ** 3 - t ** 2) * m[i + 1])
    return np.concatenate([*ra, P[-1:]])


def loft(tram, canh=18, dot=3, vuong=2.0):
    """Ống kín nối các mặt cắt. tram: (y, z, rong, tren, duoi) hoặc (x, y, z, rong, tren, duoi).

    rong: nửa bề ngang; tren: từ trục tới lưng; duoi: từ trục tới bụng. Ống đi về +z thì "tren" là phía lưng,
    ống đi xuống (chân) thì "tren" là phía trước. vuong > 2: mặt cắt vuông vai hơn."""
    T = np.array([(0, *q) if len(q) == 5 else q for q in tram], float)
    T = noi_suy(T, dot)
    T[:, 3:] = np.maximum(T[:, 3:], .0005)
    P = T[:, :3]
    t = np.gradient(P, axis=0)
    t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-9
    a = np.linspace(0, TAU, canh, endpoint=False)
    mu = lambda v: np.sign(v) * np.abs(v) ** (2 / vuong)
    c, s = mu(np.cos(a)), mu(np.sin(a))
    V = []
    for i in range(len(P)):
        ng = np.array([1.0, 0, 0]) - t[i] * t[i][0]
        ng /= np.linalg.norm(ng)
        up = np.cross(t[i], ng)
        V.append(P[i] + np.outer(c * T[i, 3], ng) + np.outer(np.where(s > 0, s * T[i, 4], s * T[i, 5]), up))
    n, m = len(P), canh
    F = [[i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j] for i in range(n - 1) for j in range(m)]
    V = np.concatenate([*V, P[:1], P[-1:]])
    F += [[(j + 1) % m, j, n * m] for j in range(m)] + [[(n - 1) * m + j, (n - 1) * m + (j + 1) % m, n * m + 1] for j in range(m)]
    return V, F


def bau(tam, r, xoay_=(0, 0, 0), muc=3):
    """Khối bầu dục: bắp thịt, má, khớp."""
    from thu_vien import _cau
    P, F = _cau(muc)
    return (xoay(*xoay_) @ (P * r).T).T + tam, F


def doi(luoi_):
    """[khối, khối soi gương qua x = 0]."""
    V, F = luoi_
    return [(V, F), (V * (-1, 1, 1), [list(f)[::-1] for f in F])]


def _tam(V, F, *sua):
    """Chạy các modifier của Blender trên lưới tạm, trả về (V, F)."""
    me = bpy.data.meshes.new("tam")
    me.from_pydata(np.asarray(V).tolist(), [], [list(map(int, f)) for f in F])
    ob = bpy.data.objects.new("tam", me)
    bpy.context.scene.collection.objects.link(ob)
    for i, (loai, dat_) in enumerate(sua):
        m = ob.modifiers.new(str(i), loai)
        for a, b in dat_.items():
            setattr(m, a, b)
    kq = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    V, F = np.array([p.co for p in kq.vertices]), [list(p.vertices) for p in kq.polygons]
    bpy.data.objects.remove(ob)
    bpy.data.meshes.remove(kq)
    bpy.data.meshes.remove(me)
    return V, F


def phap_tuyen(V, F):
    N = np.zeros((len(V), 3))
    for so in {len(f) for f in F}:
        f = np.array([q for q in F if len(q) == so])
        n = sum(np.cross(V[f[:, i]] - V[f[:, 0]], V[f[:, i + 1]] - V[f[:, 0]]) for i in range(1, so - 1))
        for i in range(so):
            np.add.at(N, f[:, i], n)
    return N / (np.linalg.norm(N, axis=1, keepdims=True) + 1e-12)


def nan_mat(V, F, tao):
    """Nặn trên da: tao = [(điểm, bán kính, cao)], bán kính là số hoặc (rx, ry, rz); x > 0 thì làm cả hai bên."""
    N, V0 = phap_tuyen(V, F), V.copy()
    for tam_, r, cao in tao:
        tam_ = np.asarray(tam_, float)
        Q = np.c_[np.abs(V0[:, 0]), V0[:, 1:]] if tam_[0] > 0 else V0
        V = V + N * (cao * np.exp(-2 * (((Q - tam_) / r) ** 2).sum(1)))[:, None]
    return V


def uv_truc(V, truc):
    """UV quấn quanh trục sống (y, z): u quanh thân, v dọc thân, mối nối nằm dưới bụng. Trả về (uv, chu vi)."""
    A = noi_suy(np.array(truc, float), 4)
    d = np.diff(A, axis=0)
    L = np.linalg.norm(d, axis=1)
    s0 = np.r_[0, np.cumsum(L)]
    Q = V[:, 1:]
    tot, s, u = np.full(len(V), 1e9), np.zeros(len(V)), np.zeros(len(V))
    for i in range(len(d)):
        h = d[i] / L[i]
        w = Q - A[i]
        t = w @ h
        t = np.clip(t, 0 if i else -9, L[i] if i < len(d) - 1 else 9)
        e = w - np.outer(t, h)
        k = np.hypot(np.hypot(e[:, 0], e[:, 1]), V[:, 0])
        g = k < tot
        tot[g], s[g] = k[g], (s0[i] + t)[g]
        u[g] = np.arctan2(V[g, 0], e[g] @ np.array([h[1], -h[0]]))  # 0 ở lưng, +-pi ở bụng
    cv = TAU * float(np.percentile(tot, 60))
    return np.stack([(u + math.pi) / TAU * cv, s], 1), cv


def loang(V, co, bien=.1, hat_=0.0):
    """Hệ số sáng tối loang nhẹ theo chỗ, để mảng lông không đều một màu."""
    x, y, z = (np.asarray(V) / co).T
    g = np.sin(x * 2.1 + z * 3.3 + 1) * .4 + np.sin(y * 4.7 - z * 2.3 + x * 5.1) * .35 + np.sin(z * 7.9 + y * 6.1 - x * 3.7) * .25
    return 1 + bien * g + (hat_ * rng_uv.uniform(-1, 1, len(x)) if hat_ else 0)


def to_mau(V, nen, vet=(), co=.12, bien=.08):
    """Tô màu lông. nen: màu nền. vet: [(tâm, bán kính, màu, mềm)] tô chồng lần lượt; tâm x > 0 thì tô cả hai bên."""
    C = np.broadcast_to(mau(nen), V.shape).copy()
    for tam_, r, c, mem in vet:
        tam_ = np.asarray(tam_, float)
        Q = np.c_[np.abs(V[:, 0]), V[:, 1:]] if tam_[0] >= 0 else V * (-1, 1, 1)
        d = np.sqrt((((Q - np.abs(tam_) * (1, 0, 0) - tam_ * (0, 1, 1)) / r) ** 2).sum(1)) * loang(V, co * .5, .12)
        w = np.clip((1 + mem - d) / (2 * mem + 1e-6), 0, 1)
        w = (w * w * (3 - 2 * w))[:, None]
        C = C * (1 - w) + mau(c) * w
    return C * loang(V, co, bien)[:, None]


def hoa(k, ds, luoi, tg, truc, to="#ffffff", tao=(), muot=6, sau=None):
    """Hoà các khối kín thành một tấm da liền rồi rút còn `tg` tam giác. Trả về (V, F) để đặt tai, lông lên đúng chỗ.

    luoi: cỡ ô (m), nhỏ hơn thì giữ chi tiết hơn; khoảng 1/60 chiều dài con vật là vừa. truc: trục sống [(y, z)] để vân lông chạy dọc thân.
    to: màu, hoặc hàm (V) -> màu từng đỉnh. sau: hàm (V) -> V chỉnh hình lần cuối."""
    so = np.cumsum([0] + [len(v) for v, _ in ds])
    V, F = _tam(np.concatenate([v for v, _ in ds]), [[i + so[n] for i in f] for n, (_, f_) in enumerate(ds) for f in f_],
                ("REMESH", {"mode": "VOXEL", "voxel_size": luoi}), ("SMOOTH", {"factor": .5, "iterations": muot}))
    if len(tao):
        V = nan_mat(V, F, tao)
    if sau:
        V = sau(V)
    V, F = _tam(V, F, ("DECIMATE", {"ratio": min(1, tg / (len(F) * 2)), "use_symmetry": True, "symmetry_axis": "X"}))
    uv, cv = uv_truc(V, truc)
    k.them(V, F, to(V) if callable(to) else to, uv=uv, vong=cv)
    return V, F


def len_da(V, diem, ra=0.0):
    """Điểm trên da gần `diem` nhất, đẩy ra xa tâm một chút."""
    i = int(np.argmin(((V - np.asarray(diem)) ** 2).sum(1)))
    return V[i] + np.asarray(diem) * 0 + ra


# ----- đầu -----
def mat(k, x, y, z, r, huong=(1, .15, .55), c="#1d120b", mi="#1b1512", dai=1.35, con=None, mi_day=.2, o_mi="goc"):
    """Hai con mắt nhỏ ướt: lòng đen bằng "men" (bóng) nằm trong hốc, có vành mi ôm quanh, đuôi mắt kéo dài.

    r: bán kính nhãn cầu (chó .013, mèo .013, trâu .03). huong: hướng nhìn của mắt trái (x > 0). con: màu tròng mắt nếu khác lòng đen (mèo, gà)."""
    for s in (1, -1):
        h = np.array([huong[0] * s, huong[1], huong[2]], float)
        h /= np.linalg.norm(h)
        ry, rx = math.atan2(h[0], h[2]), -math.asin(h[1])
        with k.tai(x * s, y, z, ry=ry, rx=rx):
            with k.chat("men"):
                k.cau(con or c, 0, 0, 0, r, r, r, 2)
                if con:
                    k.cau(c, 0, 0, r * .62, r * .5, r * .56, r * .5, 1)
            with k.o(o_mi):  # mi trên dày hơn mi dưới
                a = np.linspace(0, TAU, 13)
                k.ong(mi, [(math.cos(q) * r * dai * .86, math.sin(q) * r * .80 + r * .02, r * (.52 - .30 * math.cos(q) ** 2)) for q in a], [r * mi_day * (1.25 if math.sin(q) > .2 else .8) for q in a], 5)


def tai(k, goc, ngon, rong, sau=.35, huong=(0, 0, 1), c="#ffffff", c2="#e0b8a4", day=.004, dot=6, vong=.75, cup=0.0, xoan=1.0):
    """Đôi tai có lòng lõm: goc là chân tai trái, ngon là chóp tai, rong là bề ngang chân tai, huong là phía lòng tai quay về.

    sau: độ lõm so với bề ngang. vong: 0 nhọn như mèo, 1 tròn như voi con. cup: chóp gập về phía huong bao nhiêu mét."""
    goc, ngon, huong = (np.array(q, float) for q in (goc, ngon, huong))
    t = ngon - goc
    dai = np.linalg.norm(t)
    t /= dai
    n = huong - t * (huong @ t)
    n /= np.linalg.norm(n)
    g = np.cross(t, n)
    canh = 7
    for s in (1, -1):
        V, T, U = [], [], []
        for i in range(dot + 1):
            q = i / dot
            w = rong / 2 * ((1 - q) ** (.55 if vong > .5 else .8) * (1 + .55 * vong * math.sin(math.pi * q)) if i < dot else .02)
            p = goc + t * dai * q + n * cup * q ** 2.2
            for j in range(canh):
                a = (j / (canh - 1) - .5) * 2
                V.append(p + g * a * w + n * (sau * rong * (a * a - .55) * (1 - q * .6)) * (w / (rong / 2)) ** .5)
                T.append((q, abs(a)))
                U.append((a * w, q * dai))
        V, T, U = np.array(V), np.array(T), np.array(U)
        ngoai = V - n * day * (1 - T[:, :1] * .5) * (1 - T[:, 1:] ** 2 * .7)
        V *= (s, 1, 1)
        ngoai *= (s, 1, 1)
        F = [[i * canh + j, i * canh + j + 1, (i + 1) * canh + j + 1, (i + 1) * canh + j] for i in range(dot) for j in range(canh - 1)]
        nguoc = [f[::-1] for f in F]
        a = np.cross(V[1] - V[0], V[canh] - V[0]) @ (n * (s, 1, 1)) > 0
        k.them(V, F if a else nguoc, tron(c2, c, np.clip(T[:, 1] * 1.4 - .35 + T[:, 0] * .3, 0, 1)), uv=U)
        k.them(ngoai, nguoc if a else F, c, uv=U)
        # viền tai nối hai mặt
        vien = [i * canh for i in range(dot + 1)] + [dot * canh + j for j in range(1, canh)] + [i * canh + canh - 1 for i in range(dot - 1, -1, -1)]
        W = np.concatenate([V[vien], ngoai[vien]])
        L = len(vien)
        F = [[j, j + 1, L + j + 1, L + j] for j in range(L - 1)]
        k.them(W, [f[::-1] for f in F] if a else F, c, uv=np.tile(U[vien], (2, 1)))


def rau(k, x, y, z, dai=.07, n=4, c="#d8d2c6", day=.0009):
    """Ria mép hai bên, chỉ có ở bản gần."""
    with k.chi("gan"):
        for s in (1, -1):
            for i in range(n):
                a = (i / max(1, n - 1) - .45) * .7
                k.ong(c, [(x * s, y + a * .012, z - i * .002), (s * (x + dai * .55), y + a * dai * .45 + .004, z - dai * .12), (s * (x + dai), y + a * dai * .8 - .006, z - dai * .35)], [day, day * .8, day * .3], 3)


def sung(k, diem, r, c="#4a4440", c2="#2b2724", canh=10, khia=0, det=.6):
    """Cặp sừng: diem của sừng trái từ gốc ra ngọn, r theo từng điểm, khia: số ngấn ngang ở nửa gốc, det: dẹt."""
    P = noi_suy(np.c_[np.array(diem, float), np.asarray(r, float)], 5)
    T = np.linspace(0, 1, len(P))
    if khia:
        P2 = noi_suy(np.c_[np.array(diem, float), np.asarray(r, float)], 8)
        P, T = P2, np.linspace(0, 1, len(P2))
        P[:, 3] *= 1 + .07 * np.cos(T * khia * TAU) * np.clip(1.25 - T * 1.5, 0, 1)
    for s in (1, -1):
        k.ong(c, P[:, :3] * (s, 1, 1), P[:, 3], canh, c2=c2, det=det)


# ----- chân -----
def chan(tram, canh=14, dot=3):
    """Lưới ống chân, khớp ở gốc toạ độ, đi xuống. tram: (y, z, rong, truoc, sau). Chỗ khớp gối thì phình, cổ chân thì thắt."""
    return loft([(y, z, r, a, b) for y, z, r, a, b in tram], canh, dot)


def ban_chan(y, z, r, dai=1.35, ngon=4):
    """Bàn chân thú có đệm và ngón (chó, mèo, cọp, thỏ): danh sách khối để đưa vào hoa(..) chung với chân. y: mặt đất."""
    ds = [bau((0, y + r * .62, z), (r * .92, r * .62, r * dai * .85), muc=2)]
    for i in range(ngon):
        a = (i - (ngon - 1) / 2) / ngon * 2
        ds.append(bau((a * r * .72, y + r * .42, z + r * dai * (.92 - .32 * a * a)), (r * .27, r * .42, r * .46), muc=2))
    return ds


def vuot(k, y, z, r, dai=1.35, ngon=4, c="#2a2320"):
    """Móng vuốt nhỏ cho ban_chan cùng số liệu."""
    with k.chi("gan"):
        for i in range(ngon):
            a = (i - (ngon - 1) / 2) / ngon * 2
            zz = z + r * dai * (.92 - .32 * a * a) + r * .38
            k.ong(c, [(a * r * .74, y + r * .42, zz - r * .06), (a * r * .78, y + r * .28, zz + r * .16), (a * r * .78, y + r * .06, zz + r * .24)], [r * .1, r * .08, r * .02], 5)


def mong_che(k, y, z, r, cao, c="#2c2723"):
    """Móng chẻ đôi (trâu, bò, dê, tuần lộc). y: mặt đất; r: nửa bề ngang cả bàn; thêm hai móng đeo phía sau."""
    for s in (1, -1):
        V, m = [], 10
        for q, k1 in ((0, 1.0), (.12, 1.03), (.6, .9), (1, .74)):
            for j in range(m):
                a = j * TAU / m
                zz = math.cos(a) * r * (1.12 if math.cos(a) > 0 else .85) * k1 + (1 - q) * r * .16
                V.append((s * (r * .5 + math.sin(a) * r * .47 * k1 * (1 if math.sin(a) > 0 else .86)), y + cao * q - (cao * .22 * q if math.cos(a) < 0 else 0), z + zz))
        F = [[i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j] for i in range(3) for j in range(m)] + [list(range(m))[::-1], list(range(3 * m, 4 * m))]
        k.them(V, F if s > 0 else [f[::-1] for f in F], c)
        k.cau(c, s * r * .5, y + cao * 1.25, z - r * .95, r * .2, r * .3, r * .2, 1)


def mong_ngua(k, y, z, r, cao, c="#3a3029"):
    """Móng tròn một khối của ngựa, thành móng xiên ra trước."""
    k.tien(c, [(y, r, r * 1.08, 0, r * .18), (y + cao * .12, r * 1.02, r * 1.1, 0, r * .16), (y + cao * .9, r * .8, r * .84, 0, 0), (y + cao, r * .72, r * .76, 0, 0)], 12, tam=(0, z))


# ----- đuôi, túm lông -----
def tum_long(k, goc, huong, dai, rong, n, c, c2=None, toe=.35, ru=.25, hat_=3):
    """Túm sợi lông vót nhọn: chóp đuôi, bờm, ngực. n sợi toả quanh huong; ru: rủ xuống."""
    r_ = np.random.default_rng(hat_)
    h0 = np.array(huong, float)
    h0 /= np.linalg.norm(h0)
    for i in range(n):
        d = h0 + r_.normal(0, toe, 3)
        ng = np.cross(d, r_.normal(0, 1, 3))
        ng /= np.linalg.norm(ng)
        g = np.array(goc, float) + ng * rong * r_.random()
        k.la(c, g, d, dai * r_.uniform(.65, 1), rong * r_.uniform(.7, 1.1), c2, ru, dot=2, len_=np.cross(ng, d))


def duoi_long(k, diem, r, c="#ffffff", c2=None, n=0, dai=.06, canh=9, hat_=5):
    """Đuôi: ống mượt cộng n sợi lông rìa toả ra để viền không trơn như ống nhựa. diem từ gốc ra chóp."""
    P = noi_suy(np.c_[np.array(diem, float), np.asarray(r, float)], 4)
    k.ong(c, P[:, :3], P[:, 3], canh, c2=c2)
    r_ = np.random.default_rng(hat_)
    t = np.gradient(P[:, :3], axis=0)
    t /= np.linalg.norm(t, axis=1, keepdims=True)
    for i in range(n):
        j = int((i + .5) / n * (len(P) - 2)) + 1
        a = np.cross(t[j], r_.normal(0, 1, 3))
        a /= np.linalg.norm(a)
        k.la(c if c2 is None else tron(c, c2, np.full(5, j / len(P))), P[j, :3] + a * P[j, 3] * .72, t[j] + a * .55, dai * r_.uniform(.7, 1.1), P[j, 3] * .8, None, 0, dot=2, len_=a)


# ----- chim -----
def long_vu(k, matc, goc, huong, dai, rong, c, c2=None, lop=0.0, len_=.004, dot=4, nhon=.35, cong=0.0, hai_mat=False, lech=.06, uon=0.0, goc_rong=.45):
    """Một chiếc lông vũ nằm trên mặt cong. matc(u, v, ra) -> điểm 3D, ra là khoảng nhô khỏi mặt. Dùng với chat("la-xanh") (có gân giữa và tơ xiên).

    goc, huong: vị trí chân lông và hướng, trong hệ (u, v) của mặt. lop: lớp càng trên thì nhô càng nhiều. len_: chóp lông nhấc lên để thấy từng lớp.
    nhon: 0 chóp tròn (lông phủ), 1 chóp nhọn (lông cánh sơ cấp). cong: chóp vẹo sang bên. hai_mat: vẽ cả mặt dưới (cánh đang xoè)."""
    g, h = np.array(goc, float), np.array(huong, float)
    h /= np.linalg.norm(h)
    n = np.array([-h[1], h[0]])
    V, T, U = [], [], []
    for i in range(dot + 1):
        t = i / dot
        w = goc_rong + (1 - goc_rong) * min(1, t / .45) ** .8
        if t > .55:
            q = (t - .55) / .45
            w *= (1 - q ** 2.2) ** .5 * (1 - nhon) + (1 - q ** 1.1) * nhon
        w = max(w, .06) * rong / 2
        p = g + h * dai * t + n * cong * dai * t * t
        for s in (-1, 0, 1):
            q = p + n * s * w
            V.append(matc(q[0], q[1], lop + len_ * t + (.10 * w if s == 0 else 0) + uon * dai * t * t))
            T.append(t)
            U.append((.5 + s * .46 * w / (rong / 2), t))
    V = np.array(V, float)
    F = [q for i in range(dot) for q in ([3 * i, 3 * i + 1, 3 * i + 4, 3 * i + 3], [3 * i + 1, 3 * i + 2, 3 * i + 5, 3 * i + 4])]
    uv = np.array(U) * (bang_chat.CO_ANH["la-xanh"][0] * k.co_van / k.S if k.chat_lieu == "la-xanh" else dai)
    # mặt phải của lông quay ra phía "ra"
    ra = np.array(matc(*(g + h * dai * .5), .01), float) - np.array(matc(*(g + h * dai * .5), 0), float)
    if np.cross(V[1] - V[0], V[3] - V[0]) @ ra < 0:
        F = [f[::-1] for f in F]
    C = tron(c, c if c2 is None else c2, np.array(T)) * (1 + rng_uv.uniform(-lech, lech))
    C[1::3] *= .92
    k.them(V, F, C, uv=uv)
    if hai_mat:
        k.them(V, [f[::-1] for f in F], C * .85, uv=uv)


def canh_gap(k, matc, hang, lech=.08):
    """Cánh đang xếp: các hàng lông từ dưới lên trên. hang: [dict(n, tu, den, huong, dai, rong, c, c2, lop, nhon...)].

    tu, den: chân lông đầu và cuối của hàng trong (u, v); huong, dai: số hoặc cặp (đầu hàng, cuối hàng)."""
    for q in hang:
        q = dict(q)
        n, a, b = q.pop("n"), np.array(q.pop("tu"), float), np.array(q.pop("den"), float)
        cap = lambda v: (np.array(v[0], float), np.array(v[1], float)) if np.ndim(v[0] if np.ndim(v) else 0) or (np.ndim(v) == 1 and len(v) == 2) else (v, v)
        d, (l0, l1), lop = q.pop("huong"), cap(q.pop("dai")), q.pop("lop", 0)
        h0, h1 = (np.array(d[0], float), np.array(d[1], float)) if np.ndim(d) == 2 else (np.array(d, float),) * 2
        for i in range(n):
            t = i / max(1, n - 1)
            long_vu(k, matc, a + (b - a) * t, h0 + (h1 - h0) * t, l0 + (l1 - l0) * t, lop=lop + .0012 * i, lech=lech, **q)


def chan_chim(k, x, z, cao, r, dai, c="#c99a3c", y0=0.0, mang=False, cua=True, goi=.0, day="#4a3a26"):
    """Chân chim từ khớp cổ chân (y0 + cao) xuống mặt đất y0: ống chân có vảy, ba ngón trước một ngón sau, vuốt. mang: có màng bơi."""
    with k.tai(x, y0, z):
        ys = np.linspace(0, 1, 9)
        k.ong(c, [(0, cao * (1 - t) + r * .9 * t, goi * math.sin(math.pi * t)) for t in ys], [r * (1.25 if i in (0, 8) else 1.06 if i % 2 else .92) for i in range(9)], 8)
        ngon = [(-.5, dai), (0, dai * 1.15), (.5, dai), (math.pi, dai * .5)]
        for a, l in ngon:
            d = np.array([math.sin(a), 0, math.cos(a)])
            k.ong(c, [(0, r * 1.1, 0), d * l * .33 + (0, r * .95, 0), d * l * .62 + (0, r * .85, 0), d * l * .9 + (0, r * .5, 0)], [r * .95, r * .8, r * .78, r * .5], 7)
            if cua:
                with k.chi("gan"):
                    k.ong(day, [d * l * .86 + (0, r * .62, 0), d * l * 1.02 + (0, r * .5, 0), d * l * 1.12 + (0, r * .12, 0)], [r * .42, r * .3, r * .06], 5)
        if mang:
            P = [np.array([math.sin(a) * l * q, r * .5, math.cos(a) * l * q]) for a, l, q in ((-.5, dai, .9), (-.25, dai, .72), (0, dai * 1.15, .9), (.25, dai, .72), (.5, dai, .9))]
            for s in (1, -1):
                k.them([(0, r * .8, 0), *(p + (0, .002 * s, 0) for p in P)], [[0, i, i + 1][::s] for i in range(1, 5)], c)


def mo(k, y, z, dai, rong, cao, c="#c9973a", c2=None, det=False, cong=.25, y1=None):
    """Mỏ: trên và dưới tách nhau, có lỗ mũi. det: mỏ vịt dẹt, xoè ở đầu. (y, z) là gốc mỏ, đi về +z; y1: độ cao chóp mỏ."""
    y1 = y - cao * cong if y1 is None else y1
    if det:
        T = [(y, z - dai * .1, rong * .62, cao * .75, cao * .1), (y - cao * .25, z + dai * .25, rong * .6, cao * .55, cao * .1), (y1 + cao * .15, z + dai * .65, rong * .92, cao * .3, cao * .1), (y1, z + dai * .92, rong * .85, cao * .2, cao * .1), (y1 - cao * .1, z + dai, rong * .4, cao * .1, cao * .08)]
        D = [(y - cao * .35, z - dai * .1, rong * .55, .001, cao * .3), (y1 - cao * .1, z + dai * .5, rong * .78, .001, cao * .22), (y1 - cao * .2, z + dai * .9, rong * .6, .001, cao * .14)]
    else:
        T = [(y, z - dai * .1, rong, cao * .62, cao * .1), (y, z + dai * .3, rong * .82, cao * .55, cao * .1), (y - (y - y1) * .4, z + dai * .72, rong * .46, cao * .36, cao * .1), (y1, z + dai, rong * .1, cao * .08, cao * .06)]
        D = [(y - cao * .1, z - dai * .1, rong * .85, .001, cao * .42), (y - cao * .12, z + dai * .4, rong * .62, .001, cao * .32), (y1 + cao * .02, z + dai * .85, rong * .2, .001, cao * .12)]
    for q, m in ((T, c), (D, c2 or mau(c) * .8)):
        V, F = loft(q, 10, 3)
        k.them(V, F, m)
    with k.chi("gan"):
        for s in (1, -1):
            k.cau("#3a2a18", s * rong * (.42 if det else .66), y + cao * (.32 if det else .22), z + dai * .22, rong * .08, cao * .07, dai * .07, 1)
