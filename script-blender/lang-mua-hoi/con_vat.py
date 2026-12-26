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
    F = list({tuple(sorted(f)): f for f in F}.values())  # rút gọn đôi khi để lại hai mặt trùng nhau
    uv, cv = uv_truc(V, truc)
    k.them(V, F, to(V) if callable(to) else to, uv=uv, vong=cv)
    return V, F


def len_da(V, diem, ra=0.0):
    """Điểm trên da gần `diem` nhất, đẩy ra xa tâm một chút."""
    i = int(np.argmin(((V - np.asarray(diem)) ** 2).sum(1)))
    return V[i] + np.asarray(diem) * 0 + ra


def gian(k, x=1.0, z=1.0, y=None):
    """Co giãn cả mô hình trước k.xong(): x, z là tỉ lệ quanh gốc; y = (đáy, đỉnh) mới. Để khớp cỡ bao mà game đang dùng."""
    a, b = min(V[:, 1].min() for V in k.V), max(V[:, 1].max() for V in k.V)
    ty, dy = (1, 0) if y is None else ((y[1] - y[0]) / (b - a), y[0] - a * (y[1] - y[0]) / (b - a))
    for V in k.V:
        V[:] = V * (x, ty, z) + (0, dy, 0)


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
                    k.cau(c, 0, 0, r * .62, r * .5, r * .56, r * .5, 2)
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
        k.la(c if c2 is None else tron(c, c2, np.full(5, j / len(P))), P[j, :3] + a * P[j, 3] * .72, t[j] + a * .28, dai * r_.uniform(.7, 1.1), P[j, 3] * .8, None, 0, dot=2, len_=a)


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


# ===== TỪNG LOÀI: số liệu ở đây, script chỉ gọi với màu và tham số riêng =====
def _ong_chan(P, canh=12):
    """Chân dựng liền thân: P = [(x, y, z, rong, truoc, sau)...] từ trên xuống."""
    return doi(loft(P, canh, 3))


def cho_ta(k, nen="#e2d8cc", vet=None, o="long", tai_cup=False, duoi=True, vong=True, tg=3000, vai_z=.22, hong_z=-.22):
    """Chó cỏ không chân, dài 0,95 m chưa kể đuôi; khớp chân ở (+-.09, .34, vai_z và hong_z). Mình gọn, ngực sâu, bụng thót, cao ngang dài.
    Bắp vai, bắp đùi nở trùm qua đầu chân rời nên chỗ nối không lộ."""
    lz = vai_z - .22
    than = loft([(.53, -.355, .02, .02, .03), (.53, -.32, .062, .058, .08), (.527, -.235, .083, .075, .11), (.53, -.1, .08, .072, .088), (.518, .04 + lz * .5, .1, .088, .125),
                 (.512, .16 + lz, .106, .104, .148), (.555, .25 + lz * .7, .088, .1, .14), (.645, .302 + lz * .4, .074, .08, .095), (.725, .33 + lz * .2, .068, .064, .07)])
    dau = loft([(.768, .285, .04, .037, .038), (.774, .335, .08, .058, .064), (.77, .39, .085, .058, .066), (.752, .438, .066, .043, .053), (.734, .472, .054, .033, .047), (.724, .512, .047, .029, .041), (.717, .55, .034, .023, .032)])
    ds = [than, dau, *doi(bau((.075, .455, hong_z), (.053, .14, .098), (.15, 0, 0))), *doi(bau((.087, .365, hong_z + .005), (.049, .09, .068))),
          *doi(bau((.08, .465, vai_z - .015), (.05, .14, .078), (-.12, 0, 0))), *doi(bau((.087, .368, vai_z), (.046, .085, .056))), *doi(bau((.046, .742, .405), (.038, .036, .05)))]
    vet = vet or [((0, .36, .1), (.09, .06, .4), "#ffffff", .4), ((0, .42, .3), (.07, .13, .07), "#ffffff", .4), ((0, .7, .56), (.05, .055, .1), "#6b5a50", .5), ((0, .6, -.1), (.05, .05, .35), "#c0b0a0", .6)]
    with k.chat("long", co=.7), k.o(o):
        V, F = hoa(k, ds, .0095, tg, [(.5, -.36), (.48, 0), (.5, .2), (.72, .33), (.76, .4), (.71, .58)], muot=4,
                   to=lambda V: to_mau(V, nen, vet, bien=.1),
                   tao=[((.05, .777, .447), .016, -.008), ((.047, .8, .44), (.02, .008, .012), .005), ((0, .8, .41), (.008, .03, .04), -.004), ((.03, .702, .53), (.012, .006, .05), -.005), ((.09, .43, hong_z + .12), (.03, .06, .03), -.008), ((.1, .45, vai_z - .11), (.03, .09, .025), -.006)])
        if tai_cup:
            tai(k, (.056, .812, .355), (.142, .7, .372), .085, huong=(-.5, -.1, -.4), c=nen, c2="#a9826c", vong=.9, cup=-.02, day=.008, sau=.2)
        else:
            tai(k, (.05, .803, .35), (.088, .895, .345), .074, huong=(.35, .1, 1), c=nen, c2="#cbb0a0", vong=.35, day=.007)
        if duoi:
            duoi_long(k, [(0, .535, -.335), (0, .62, -.42), (.005, .73, -.445), (.02, .81, -.385), (.035, .8, -.3)], [.03, .036, .038, .033, .01], c=nen, c2="#ffffff", n=46, dai=.055)
        with k.chi("gan"):  # lông gáy và ức xù nhẹ
            tum_long(k, (0, .5, .30 + lz * .7), (0, -1, .35), .07, .028, 26, "#ffffff", toe=.3, ru=.1)
    mat(k, .0495, .778, .441, .0115, huong=(.75, .1, .75), c="#26150b")
    with k.chat("cao-su"):
        k.cau("#191514", 0, .724, .563, .02, .015, .013, 2)
        for s in (1, -1):
            k.ong("#1c1513", [(0, .688, .56), (.022 * s, .685, .543), (.036 * s, .688, .505), (.045 * s, .7, .468)], [.0025, .003, .003, .001], 4)
    rau(k, .028, .708, .53, .05)
    if vong:
        with k.chat("vai", co=.3):
            k.vanh("#8f2f28", 0, .655, .312 + lz * .4, .079, .007, rx=.45, canh=24, ngang=6)
        with k.chat("dong"):
            k.cau("#b8923c", 0, .607, .392 + lz * .4, .013, .015, .013, 1)


def chan_cho(k, nen="#e2d8cc", ban="#ffffff", o="long", dai=.34, s=1.0, tg=620, sau=False):
    """Chân chó, mèo: khớp ở gốc, đứng xuống -dai. sau: chân sau, gối đưa ra trước, nhượng gập ra sau, cổ chân thẳng xuống; chạm đất cùng chỗ với chân trước."""
    d = dai / .34
    CHAN_SAU = [(.05, 0, .026, .032, .036), (0, .002, .035, .05, .056), (-.05, .01, .035, .052, .058), (-.1, .017, .03, .041, .05), (-.145, .008, .024, .027, .036), (-.185, -.018, .019, .02, .025), (-.218, -.043, .018, .019, .024), (-.238, -.049, .017, .018, .02), (-.27, -.039, .0155, .015, .0155), (-.3, -.024, .016, .0155, .016), (-.325, -.006, .019, .019, .017)]
    ds = [chan([(y * d, z * s, a * s, b * s, c * s) for y, z, a, b, c in CHAN_SAU] if sau else [(.05 * d, 0, .026 * s, .028 * s, .032 * s), (.0, 0, .034 * s, .038 * s, .042 * s), (-.09 * d, -.004, .029 * s, .031 * s, .035 * s), (-.15 * d, -.01, .025 * s, .024 * s, .03 * s), (-.22 * d, -.002, .02 * s, .02 * s, .021 * s), (-.29 * d, .004, .022 * s, .022 * s, .022 * s), (-.32 * d, .008, .02 * s, .02 * s, .02 * s)]),
          *ban_chan(-dai, .014 * s, .037 * s, 1.3)]
    with k.chat("long", co=.7), k.o(o):
        hoa(k, ds, .0055 * s, tg, [(.05, 0), (-dai, 0)], muot=3, to=lambda V: to_mau(V, nen, [((0, -dai, .02), (.09, .1 * d, .12), ban, .35)]))
    vuot(k, -dai, .012 * s, .036 * s, 1.25)


def meo_muop(k, nen="#cfc6ba", soc="#6d6258", bung="#ffffff", o="long", chan_lien=True, duoi=True, tg=3900, tron="#b9a13a"):
    """Mèo mướp cao 0,6 m tính cả đuôi, vằn dọc sườn; chan_lien: có sẵn bốn chân đứng."""
    than = loft([(.3, -.235, .015, .015, .02), (.298, -.21, .045, .035, .05), (.292, -.13, .066, .054, .068), (.286, -.02, .068, .053, .076), (.284, .07, .063, .06, .076), (.312, .14, .055, .06, .068), (.365, .175, .047, .046, .048), (.405, .195, .045, .04, .043)])
    dau = loft([(q[0] - .035, q[1] + .012, *q[2:]) for q in ((.468, .135, .02, .02, .02), (.474, .165, .055, .043, .046), (.472, .21, .067, .05, .052), (.462, .25, .054, .04, .044), (.45, .28, .034, .023, .03), (.446, .302, .021, .013, .02))])
    ds = [than, dau, *doi(bau((.026, .405, .284), (.024, .02, .026))), *doi(bau((.046, .245, -.152), (.037, .088, .068), (.2, 0, 0))), *doi(bau((.047, .24, .108), (.034, .085, .048)))]
    if chan_lien:
        ds += _ong_chan([(.05, .25, .115, .026, .03, .034), (.052, .17, .108, .02, .02, .024), (.052, .09, .112, .015, .015, .016), (.052, .03, .118, .016, .017, .015)])
        ds += _ong_chan([(.052, .25, -.14, .028, .045, .045), (.055, .165, -.135, .022, .03, .03), (.056, .1, -.175, .014, .015, .017), (.056, .05, -.168, .013, .014, .014), (.056, .022, -.155, .015, .016, .015)])
        for x, z in ((.052, .125), (.056, -.145)):
            for v, f in ban_chan(0, z, .024, 1.25):
                ds += doi((v + (x, 0, 0), f))

    def to(V):
        C = to_mau(V, nen, [((0, .2, .02), (.05, .045, .25), bung, .4), ((0, .3, .2), (.04, .08, .05), bung, .4), ((0, .395, .312), (.042, .03, .05), bung, .4)] + ([((.054, 0, 0), (.05, .045, .4), bung, .3)] if chan_lien else []), bien=.06)
        # vằn (đầu tính theo chỗ cũ, cao hơn .035): sọc đứng quanh thân, vòng quanh chân, chữ M trên trán
        x, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]
        n = np.sin(x * 60) * .25 + np.sin(y * 45 + 1) * .3
        v = np.clip(np.sin(z * 105 + n * 2.2 + y * 14) * 3 - .6, 0, 1) * np.clip((y - .225) / .04, 0, 1) * np.clip((.2 - z) / .06, 0, 1)
        v = np.maximum(v, np.clip(np.sin(y * 150 + n) * 2 - .8, 0, 1) * (y < .235) * np.clip((y - .05) / .03, 0, 1) * (x > .02) * .8)
        v = np.maximum(v, np.clip(1 - np.abs(x - .012) / .012, 0, 1) * (y > .3) * (z < .12) * .9)
        y, z = y + .035, z - .012
        v = np.maximum(v, np.clip(np.cos(x * 230) * 2 - .8, 0, 1) * np.clip((y - .49) / .012, 0, 1) * (z > .15))
        v = np.maximum(v, np.clip(1 - np.abs(y - .467 - (.235 - z) * .3) / .006, 0, 1) * (z < .24) * (z > .16) * (x > .045))
        return C * (1 - v[:, None] * .85) + mau(soc) * v[:, None] * .85
    with k.chat("long", co=.4), k.o(o):
        hoa(k, ds, .0062, tg, [(.3, -.23), (.29, .05), (.33, .15), (.425, .2), (.415, .31)], muot=4, to=to,
            tao=[((.031, .443, .274), .014, -.007), ((0, .433, .297), (.008, .02, .02), .002), ((.075, .25, -.09), (.02, .04, .016), -.006)])
        tai(k, (.039, .471, .212), (.058, .532, .209), .05, huong=(.3, .1, 1), c=nen, c2="#d8b0a2", vong=.1, day=.004, sau=.4)
        if duoi:
            P = noi_suy([(0, .305, -.225), (0, .34, -.31), (.01, .44, -.385), (.035, .55, -.395), (.06, .615, -.335)], 5)
            r = np.interp(np.linspace(0, 1, len(P)), [0, .2, .9, 1], [.019, .021, .017, .006])
            V, F = loft(np.c_[P, r, r, r], 10, 2)
            d = np.arange(len(V)) // 10
            k.them(V, F, np.where(((d % 6 < 2) | (d > len(V) // 10 - 5))[:, None], mau(soc), mau(nen)))
            with k.chi("gan"):
                duoi_long(k, P[::4], r[::4] * .6, c=nen, n=70, dai=.03, canh=4)
    mat(k, .0325, .444, .2695, .0115, huong=(.5, .06, 1), con=tron, dai=1.25)
    with k.chat("cao-su"):
        k.cau("#b8766c", 0, .4205, .3175, .0075, .0055, .005, 1)
    rau(k, .02, .408, .304, .1, 4)


def trau_nuoc(k, nen="#ffffff", o="long", s_sung=1.0, tg=3300, duoi=True, toi="#59504b", c_sung="#4e4641"):
    """Trâu không chân, lưng cao 1,6 m; khớp chân ở (+-.32, .75, +-.65). s_sung = 0: không sừng."""
    than = loft([(1.3, -1.06, .06, .05, .1), (1.27, -.98, .22, .15, .3), (1.22, -.75, .37, .27, .42), (1.15, -.4, .45, .37, .48), (1.12, 0, .49, .42, .53), (1.14, .35, .44, .43, .5), (1.18, .62, .33, .41, .44), (1.24, .84, .2, .27, .34), (1.33, 1.0, .165, .18, .22)], 24)
    dau = loft([(1.41, .9, .1, .08, .1), (1.42, 1.02, .175, .12, .17), (1.36, 1.17, .165, .12, .17), (1.27, 1.33, .13, .1, .125), (1.18, 1.46, .128, .085, .095), (1.13, 1.55, .105, .055, .065)])
    ds = [than, dau, *doi(bau((.24, 1.08, -.72), (.2, .42, .3), (.12, 0, 0))), *doi(bau((.32, .82, -.66), (.175, .29, .235))), *doi(bau((.27, 1.12, .58), (.17, .44, .24), (-.15, 0, 0))), *doi(bau((.32, .82, .65), (.17, .29, .215))),
          bau((0, .93, .92), (.07, .22, .16), (.5, 0, 0))]
    suon = [((.47, 1.12, z), (.2, .26, .028), -.022) for z in np.arange(-.3, .36, .11)]
    with k.chat("long", co=1.1), k.o(o):
        hoa(k, ds, .032, tg, [(1.25, -1.05), (1.12, 0), (1.2, .7), (1.4, 1.02), (1.13, 1.55)], muot=4,
            to=lambda V: to_mau(V, nen, [((0, 1.12, 1.57), (.16, .12, .13), toi, .35), ((0, .62, 0), (.4, .18, .9), "#cfc6bd", .5), ((0, .95, 1.0), (.16, .07, .13), "#efe6da", .4), ((.17, 1.4, 1.2), (.06, .06, .08), "#a89c92", .5)], co=.5, bien=.14),
            tao=suon + [((.27, 1.47, -.55), (.1, .07, .1), .05), ((.12, 1.42, -.95), (.07, .07, .08), .03), ((.4, 1.22, -.42), (.15, .12, .11), -.05), ((0, 1.56, .5), (.1, .1, .3), .02), ((.153, 1.4, 1.19), .035, -.022), ((.15, 1.44, 1.18), (.04, .018, .04), .014), ((.05, 1.165, 1.55), (.02, .017, .02), -.02), ((.1, 1.1, 1.45), (.04, .01, .1), -.012)])
        tai(k, (.165, 1.42, 1.0), (.43, 1.37, .93), .15, huong=(.1, -.15, 1), c=nen, c2="#b39a90", vong=.95, day=.014, sau=.3)
        if duoi:
            k.ong(nen, [(0, 1.4, -1.03), (0, 1.25, -1.14), (.01, .95, -1.19), (.03, .66, -1.2)], [.05, .036, .026, .018], 9)
            tum_long(k, (.03, .7, -1.2), (0, -1, 0), .32, .03, 26, "#3a3330", toe=.1, ru=0)
    mat(k, .152, 1.402, 1.185, .026, huong=(1, .1, .45), c="#1c110b")
    if s_sung:
        with k.chat("go-tron", co=.6):
            sung(k, [(.12, 1.5, 1.03), (.34, 1.53, .95), (.6, 1.6, .78), (.715, 1.74, .54), (.6, 1.92, .33)], [.075, .07, .054, .036, .008], c=c_sung, c2="#22201f", canh=8, khia=12, det=.72)


def chan_trau(k, nen="#ffffff", o="long", dai=.75, s=1.0, tg=560, bung="#c9beb4", mong="#2a2623", sau=False):
    """Chân trâu, khớp ở gốc, gối nổi xương, móng chẻ. sau: đùi bản to, nhượng gập ra sau, ống chân dốc nhẹ xuống móng."""
    d = dai / .75
    CHAN_SAU = [(.1, 0, .115, .13, .15), (-.02, .012, .135, .165, .18), (-.13, .035, .118, .15, .165), (-.23, .03, .092, .112, .13), (-.32, -.02, .07, .08, .095), (-.39, -.072, .066, .068, .088), (-.44, -.09, .066, .064, .078), (-.51, -.075, .056, .054, .06), (-.58, -.05, .056, .055, .058), (-.64, -.018, .076, .074, .078), (-.685, .01, .078, .076, .066)]
    ds = [chan([(y * d, z * d, a * s, b * s, c * s) for y, z, a, b, c in CHAN_SAU] if sau else [(.1 * d, 0, .12 * s, .13 * s, .14 * s), (-.02 * d, 0, .14 * s, .15 * s, .165 * s), (-.18 * d, -.01, .115 * s, .12 * s, .13 * s), (-.3 * d, 0, .088 * s, .1 * s, .085 * s), (-.36 * d, .005, .09 * s, .098 * s, .085 * s), (-.44 * d, 0, .068 * s, .068 * s, .07 * s), (-.56 * d, 0, .064 * s, .064 * s, .066 * s), (-.63 * d, .01, .08 * s, .08 * s, .086 * s), (-.68 * d, .02, .08 * s, .08 * s, .07 * s)], 16)]
    with k.chat("long", co=1.1), k.o(o):
        hoa(k, ds, .016 * s, tg, [(.1, 0), (-dai, 0)], muot=2, to=lambda V: to_mau(V, nen, [((0, -.5 * d, 0), (.2, .22 * d, .3), bung, .5)], co=.3))
    with k.chat("go-tron", co=.4):
        mong_che(k, -dai, .02 * s, .098 * s, .105 * d, mong)


# ----- gia cầm -----
def gia_cam(k, loai="ga", o="long", duoi=True, y=None, nen="#ffffff", toi="#8f857a", c_canh=None, c_co=None, c_duoi=None, mo_mau="#c08a3a", tg=2600):
    """Gà mái, gà trống, vịt: thân, cổ, đầu, cánh xếp từng lớp lông, đuôi. y: độ cao tâm thân."""
    vit, trong = loai == "vit", loai == "trong"
    y = (.085 if vit else .27) if y is None else y
    Y = lambda P: [(p[0] + y, *p[1:]) for p in P]
    if vit:
        than = loft(Y([(.055, -.3, .012, .01, .012), (.04, -.25, .05, .035, .04), (.02, -.16, .1, .07, .085), (0, -.04, .135, .1, .11), (0, .07, .132, .1, .11), (.025, .15, .095, .085, .1), (.08, .18, .055, .055, .062), (.13, .172, .039, .041, .043), (.18, .165, .035, .035, .036), (.215, .172, .036, .034, .035)]), 20)
        dau = loft(Y([(.25, .128, .02, .02, .02), (.262, .158, .045, .036, .038), (.264, .2, .05, .037, .04), (.254, .238, .038, .028, .031), (.242, .262, .027, .018, .021)]))
        W = np.array([(-.4, .03, .03, .02), (-.25, .04, .062, .042), (-.16, .02, .105, .075), (-.04, 0, .137, .1), (.08, 0, .127, .1), (.16, .03, .087, .08)])
    else:
        q = 1.0
        than = loft(Y([(.1, -.25, .015, .015, .02), (.08, -.21, .05, .04, .05), (.03, -.13, .095, .085, .09), (.0, -.02, .122, .1, .115), (.01, .08, .11, .1, .115), (.06, .14, .075, .085, .1), (.15, .155, .046, .05, .058), (.24, .16, .032, .034, .036), (.3, .172, .028, .026, .028)]), 20)
        dau = loft(Y([(.325, .13, .014, .014, .014), (.33, .155, .031, .029, .029), (.33, .188, .033, .03, .031), (.322, .218, .022, .02, .022), (.316, .235, .014, .013, .014)]))
        W = np.array([(-.36, .07, .02, .02), (-.21, .076, .058, .043), (-.13, .03, .099, .087), (-.02, 0, .125, .102), (.08, .01, .113, .102), (.14, .06, .078, .087)])
    ds = [than, dau]
    if not vit:
        ds += doi(bau((.055, y - .09, .0), (.034, .055, .045)))
    c_canh, c_co, c_duoi = c_canh or (nen, toi), c_co or (nen, toi), c_duoi or (nen, toi)
    hy = y + (.262 if vit else .33)
    vet = [((0, y - .1, 0), (.12, .06, .25), "#ffffff" if nen == "#ffffff" else nen, .5)]
    if trong:
        vet = [((0, y - .06, .1), (.14, .1, .16), "#3a2318", .5), ((0, hy, .18), (.05, .06, .07), "#a5301f", .3), ((0, y + .1, -.1), (.12, .06, .16), "#7c3218", .5)]
    elif not vit:
        vet += [((0, hy - .005, .195), (.035, .03, .032), "#c8604a", .3)]
    with k.chat("vay", co=.26), k.o(o):
        hoa(k, ds, .0085, tg, [(y + .06, -.28), (y, 0), (y + .1, .15), (hy, .17), (hy, .24)], muot=4, to=lambda V: to_mau(V, nen, vet, co=.035 if vit else .06, bien=.2 if vit and o == "long" else .1), tao=[((.045, hy + .008, .2), .012, -.004)])
    with k.chat("la-xanh"), k.o(o):
        for s in (1, -1):
            def m(u, v, ra):  # u lui về sau, v leo từ sườn lên lưng theo mặt cắt thân
                yc, rx, ry = (np.interp(-.03 - u, W[:, 0], W[:, i]) for i in (1, 2, 3))
                g = min(1.42, (v + .01) / .085)
                t = min(1, max(0, (g - .45) / .75))  # mép trên chìm dần vào lưng, không để vểnh thành gờ
                ra = .003 + ra * (1 - .75 * t) - .016 * t
                ra -= .012 * min(1, max(0, -.035 - u) / .06) + .009 * min(1, max(0, .5 - g) / .8)  # mép trước, mép dưới cánh áp sát sườn, không hở như mảnh vỏ
                return s * (rx + ra) * math.cos(g), y + yc + (ry + ra) * math.sin(g), -.03 - u
            c1, c2 = c_canh
            canh_gap(k, m, [
                dict(n=7, tu=(.03, -.045), den=(.05, .065), huong=((1, .0), (1, .03)), dai=(.2, .16), rong=.042, c=c2, c2=c2, lop=.0, nhon=.55),
                dict(n=8, tu=(-.03, -.06), den=(.0, .08), huong=((1, .0), (1, .02)), dai=(.13, .13), rong=.04, c=c1, c2=c2, lop=.008, nhon=.1),
                dict(n=8, tu=(-.07, -.055), den=(-.05, .085), huong=((1, -.08), (1, .05)), dai=(.085, .085), rong=.036, c=c1, c2=c1, lop=.015, nhon=0),
                dict(n=7, tu=(-.105, -.04), den=(-.09, .075), huong=((1, -.1), (1, .05)), dai=(.06, .06), rong=.032, c=c1, c2=c1, lop=.021, nhon=0)])
        # lông cổ phủ xuống vai
        c1, c2 = c_co
        if not vit:
            for h in range(5):
                t = h / 4
                for i in range(12):
                    a = (i + .5 * (h % 2)) * TAU / 12
                    r0 = .029 + .03 * t + .012 * t * t
                    p = np.array([math.sin(a) * r0, hy - .045 - .15 * t, .158 - .01 * t + math.cos(a) * r0])
                    d = np.array([math.sin(a) * (.3 + .25 * t), -1, math.cos(a) * (.3 + .25 * t) - .05])
                    k.la(c1, p, d, .1 if trong else .075, .026 if trong else .03, c2, .02, dot=2, phap=(math.sin(a), .3, math.cos(a)), len_=(math.sin(a), 0, math.cos(a)))
        if duoi and not trong:
            duoi_chim(k, y + (.055 if vit else .1), -.2, .135 if vit else .19, .25 if vit else .95, *c_duoi, n=9)
    if trong:
        duoi_ga_trong(k, y + .1, -.2)
    mat(k, .0425 if vit else .0285, hy + .012, .207 if vit else .196, .007 if vit else .007, huong=(1, .08, .25), con=None if vit else "#b8662a", dai=1.3)
    if vit:
        with k.chat("son"):
            mo(k, hy - .012, .252, .076, .026, .026, mo_mau, det=True, y1=hy - .032)
    else:
        with k.chat("son"):
            mo(k, hy - .012, .226, .046, .0125, .015, mo_mau, cong=.55)
        with k.chat("da-nguoi"):
            mao_ga(k, hy, trong)


def mao_ga(k, hy, to_):
    """Mào cờ răng cưa và hai tích dưới mỏ."""
    c, h = "#b3261f", .062 if to_ else .034
    n = 5
    z = np.linspace(.115 if to_ else .13, .228, 2 * n + 1)
    tren = [hy + .018 + h * (1 - abs(i / n - .95) ** 2 * .6) * (1 if i % 2 else .58) for i in range(2 * n + 1)]
    for s in (1, -1):
        V = [(s * .0055, hy + .02, a) for a in z] + [(s * .0045, (hy + .02 + b) / 2, a) for a, b in zip(z, tren)] + [(0, b, a) for a, b in zip(z, tren)]
        m = 2 * n + 1
        F = [[r * m + i, r * m + i + 1, (r + 1) * m + i + 1, (r + 1) * m + i] for r in range(2) for i in range(m - 1)]
        k.them(V, [f[::-1] for f in F] if s > 0 else F, c)
        q = 1.7 if to_ else .8
        k.cau(c, s * .011, hy - .028 - .016 * q, .222, .005, .019 * q, .012 * q, 2, xoay_=(.1, 0, s * .12))
        k.cau("#d8b8a4" if not to_ else "#c23a2c", s * .031, hy - .012, .172, .004, .012, .009, 1)


def duoi_chim(k, y, z, dai, doc, c, c2, n=9, rong=.04, xoe=.5):
    """Đuôi xoè hai lớp; doc: độ hếch lên."""
    for lop, (m, l) in enumerate(((n, 1.0), (n - 2, .68), (n - 4, .42))):
        for i in range(m):
            t = (i / (m - 1) - .5) * 2
            k.la(c2 if lop == 0 else c, (t * .025, y - abs(t) * .025 + lop * .008, z + .01), (t * xoe, doc - abs(t) * .22 + lop * .06, -1), dai * l * (1 - .12 * t * t), rong, c2 if lop < 2 else c, .05, dot=3, phap=(t * .6, 1, doc), len_=(0, 1, .3))


def duoi_ga_trong(k, y, z):
    """Lông đuôi gà trống: chùm lông liềm cong vòng, đen ánh xanh."""
    r_ = np.random.default_rng(4)
    with k.chat("la-xanh"):
        for i in range(26):
            t = (i % 13 / 12 - .5) * 2
            tren = i < 13
            l = (.62 if tren else .45) * (1 - .25 * abs(t)) * r_.uniform(.88, 1.05)
            a0, cg = (1.15 if tren else .75) + r_.uniform(-.1, .1), 2.7 if tren else 1.9
            P, p, a, m = [], np.array([t * .03, y - .01, z + .02]), a0, 8
            for j in range(m + 1):
                P.append(p.copy())
                a = a0 - cg * (j / m) ** 1.25
                p = p + np.array([t * .16, math.sin(a), -math.cos(a)]) * l / m
            P = np.array(P)
            w = .021 * np.interp(np.linspace(0, 1, m + 1), [0, .15, .75, .92, 1], [.45, 1, 1, .7, .08])
            c = ("#16382f", "#1b2f3d", "#1f2a26", "#23483a")[i % 4]
            for s in (1, -1):  # hai mặt nghiêng quanh sống lông
                V = np.concatenate([P + [0, .0, 0], P + np.stack([s * w * .85, -w * .55, 0 * w], 1)])
                F = [[j, j + 1, m + 2 + j, m + 1 + j] for j in range(m)]
                uv = np.stack([np.r_[np.full(m + 1, .5), np.full(m + 1, .5 + s * .45)], np.tile(np.linspace(0, 1, m + 1), 2)], 1) * .5
                C = tron(c, "#2f5a4a", np.tile(np.linspace(0, .8, m + 1), 2))
                k.them(V, F, C, uv=uv).them(V, [f[::-1] for f in F], C * .8, uv=uv)
        for i in range(18):  # lông mã rủ hai bên hông
            s = 1 if i % 2 else -1
            k.la("#c06a24", (s * (.02 + .009 * (i % 5)), y + .012 - .006 * (i % 5), z + .11 - .011 * (i // 2)), (s * .6, -.55, -.9), .1, .02, "#d99a3c", .35, dot=2, phap=(s, .5, 0), len_=(s, 0, 0))


def co_bay(k):
    """Cò trắng đang bay: cổ gập chữ S, chân duỗi sau. Gốc ở vai."""
    than = loft([(.0, -.36, .012, .012, .012), (.0, -.28, .05, .035, .04), (0, -.12, .092, .07, .085), (.005, .06, .1, .08, .095), (.01, .2, .07, .065, .08), (-.02, .29, .038, .04, .05)], 18)
    co_ = loft([(-.0, .2, .045, .04, .05), (-.055, .31, .04, .034, .045), (-.045, .385, .03, .03, .03), (.02, .37, .026, .026, .026), (.075, .365, .024, .024, .024), (.098, .41, .026, .024, .024), (.1, .455, .03, .026, .026), (.092, .5, .02, .017, .017), (.088, .525, .01, .009, .009)], 12, 4)
    with k.chat("vay", co=.38):
        hoa(k, [than, co_], .009, 2200, [(0, -.34), (0, .2), (.09, .5)], muot=3, to=lambda V: to_mau(V, "#f1efe9", [((0, -.08, 0), (.1, .05, .4), "#d9d6d0", .6)], bien=.03), tao=[((.027, .108, .47), .01, -.003)])
    with k.chat("la-xanh"):
        duoi_chim(k, .0, -.27, .16, .0, "#f4f2ec", "#e6e3dc", n=9, rong=.05, xoe=.42)
    mat(k, .0225, .107, .474, .0065, huong=(1, .05, .3), con="#d9b43a", mi="#b9b06a")
    with k.chat("son"):
        mo(k, .09, .515, .235, .011, .013, "#c98f2c", cong=.6)
        for s in (1, -1):
            P = [(.035 * s, -.03, -.24), (.034 * s, -.035, -.42), (.033 * s, -.03, -.62)]
            k.ong("#2c2b28", P, [.011, .008, .007], 7).cau("#2c2b28", .0335 * s, -.032, -.42, .0105, .011, .015, 1)
            for j in (-.12, 0, .12):
                k.ong("#33312c", [P[-1], (.033 * s + j * .1, -.036, -.68), (.033 * s + j * .16, -.028, -.745)], [.006, .005, .002], 4)


def canh_co(k, s):
    """Một cánh cò xoè, khớp vai ở gốc, vươn ra 1,35 m; lông sơ cấp, thứ cấp và hai lớp lông phủ."""
    # sống cánh: vai, khuỷu lùi sau, cổ tay nhô trước, đầu cánh
    song = noi_suy([(0, .0, .1), (.28, .03, .06), (.6, .035, .13), (.95, .02, .08)], 6)
    f = lambda t: np.array([np.interp(t, np.linspace(0, 1, len(song)), song[:, i]) for i in range(3)])
    m = lambda u, v, ra: (s * u, np.interp(u, song[:, 0], song[:, 1]) * (1 if u < .95 else 1) + ra - .035 * max(0, u - .95) - .1 * max(0, .0 - v) ** 2, v)
    with k.chat("la-xanh"):
        for i in range(21):
            t = i / 20
            p = f(min(1, t * 1.02))
            a = 0 if t < .5 else (t - .5) / .5
            goc = a ** 1.3 * 1.15
            long_vu(k, m, (p[0], p[2] - .02), (math.sin(goc) + .06, -math.cos(goc)), .27 + .13 * a, .075 - .015 * a, "#f3f1eb", "#e2dfd8", lop=-.004 - .0008 * i, nhon=.15 + .4 * a, cong=-.04 * a, hai_mat=True, len_=0, lech=.03)
        for hang_, (n, l, lui, w) in enumerate(((18, .17, .0, .07), (18, .1, .02, .06))):
            for i in range(n):
                t = i / (n - 1) * .97
                p = f(t)
                goc = max(0, t - .5) * 1.6
                long_vu(k, m, (p[0], p[2] + lui - .01), (math.sin(goc) + .05, -math.cos(goc)), l, w, "#f8f6f1", "#efece6", lop=.006 + .007 * hang_, nhon=0, len_=.002, lech=.02, dot=3)
    with k.chat("vay", co=.38):
        r = np.interp(np.linspace(0, 1, len(song)), [0, .3, .65, 1], [.04, .034, .024, .007])
        k.ong("#f4f2ec", song * (s, 1, 1), r, 9, det=.7)


def _tua_bom(k, P, c, c2, dai, s=1, n=60, rong=.05):
    """Bờm rủ một bên cổ: lá mảnh mọc dọc sống cổ P."""
    r_ = np.random.default_rng(7)
    P = noi_suy(np.array(P, float), 6)
    for i in range(n):
        p = P[int((i + .5) / n * len(P))]
        b = s if r_.random() < .8 else -s
        k.la(c, p + r_.normal(0, .006, 3), (b * .75, .35, r_.normal(-.25, .15)), dai * r_.uniform(.7, 1.1), rong * r_.uniform(.6, 1.1), c2, 1.5, dot=3, phap=(b, .3, 0), len_=(b, .4, 0))


def ngua_ta(k, m, bom, yen=True, mom="#3a2a24", tg=2600):
    """Ngựa ta không chân; khớp háng ở y = 1,08, x = +-.2."""
    than = loft([(1.52, -.99, .05, .05, .12), (1.5, -.94, .16, .13, .24), (1.42, -.72, .265, .255, .32), (1.39, -.4, .27, .235, .31), (1.35, 0, .295, .255, .36), (1.37, .35, .27, .315, .37), (1.42, .58, .225, .32, .37), (1.55, .77, .165, .27, .33), (1.77, .9, .12, .2, .24), (1.98, 1.01, .098, .15, .18), (2.14, 1.09, .085, .1, .13)], 22)
    dau = loft([(2.26, 1.02, .05, .04, .06), (2.25, 1.11, .098, .08, .13), (2.17, 1.25, .098, .08, .15), (2.06, 1.4, .075, .065, .105), (1.95, 1.55, .058, .053, .075), (1.865, 1.68, .06, .05, .068), (1.805, 1.755, .052, .042, .056), (1.775, 1.80, .03, .022, .035)])
    ds = [than, dau, *doi(bau((.15, 1.3, -.66), (.125, .34, .26))), *doi(bau((.18, 1.06, -.66), (.132, .28, .19))), *doi(bau((.15, 1.36, .52), (.105, .36, .21), (-.2, 0, 0))), *doi(bau((.18, 1.06, .6), (.125, .27, .165))), bau((0, 1.28, .74), (.13, .17, .1))]
    with k.chat("long", co=1.0):
        hoa(k, ds, .024, tg, [(1.5, -.98), (1.36, 0), (1.45, .62), (2.2, 1.1), (1.8, 1.78)], muot=4,
            to=lambda V: to_mau(V, m, [((0, 1.79, 1.77), (.09, .1, .13), mom, .4), ((.09, 2.18, 1.3), (.05, .05, .06), mom, .7)], co=.35, bien=.12),
            tao=[((.088, 2.17, 1.3), .03, -.02), ((.088, 2.205, 1.3), (.03, .016, .04), .012), ((.075, 2.06, 1.42), (.02, .02, .14), .012), ((.05, 1.835, 1.765), (.018, .024, .02), -.02), ((.1, 2.12, 1.2), (.03, .1, .07), .012), ((.24, 1.45, .3), (.1, .3, .05), -.02), ((.25, 1.3, -.42), (.1, .28, .05), -.025), ((.12, 1.75, .84), (.05, .3, .04), -.012), ((.05, 1.79, 1.72), (.04, .008, .06), -.008)])
        tai(k, (.055, 2.31, 1.07), (.078, 2.475, 1.1), .075, huong=(.4, 0, 1), c=m, c2=mom, vong=.75, day=.008, sau=.5)
    with k.chat("long", co=.7):
        _tua_bom(k, [(0, 2.33, 1.12), (0, 2.3, 1.02), (0, 2.1, .88), (0, 1.9, .73), (0, 1.76, .56)], bom, bom, .3, 1, 42, .085)
        tum_long(k, (0, 2.32, 1.12), (.1, -.35, 1), .2, .03, 9, bom, toe=.15, ru=.3)
        r_ = np.random.default_rng(2)
        for i in range(15):  # đuôi bay khi phi: từng lọn dẹt vót nhọn
            a, b = (i % 5 - 2) / 2, i // 5
            l = r_.uniform(.88, 1.0)
            P = [(a * .018, 1.585 + b * .012, -.93), (a * .05, 1.625 - b * .03, -1.1), (a * .085, 1.45 - b * .06, -1.1 - .3 * l), (a * .11, 1.05 - b * .07, -1.1 - .55 * l), (a * .13 + r_.normal(0, .02), .57 - b * .04 + .08 * abs(a), -1.1 - .72 * l)]
            k.ong(bom, noi_suy(P, 2), np.interp(np.linspace(0, 1, 9), [0, .3, .75, 1], [.022, .036, .03, .002]), 4, det=.6)
    mat(k, .09, 2.176, 1.3, .021, huong=(1, .1, .45), c="#1c100a")
    if not yen:
        return
    mc = lambda z: [np.interp(z, (-.4, 0, .35), q) for q in ((1.39, 1.35, 1.37), (.27, .295, .27), (.235, .255, .315), (.31, .36, .37))]

    def khoac(c, z0, z1, g, day, vien=None):
        """Tấm phủ ôm lưng từ z0 tới z1, xuống hai bên tới góc g."""
        n, m_ = 15, 6
        for ra, dao in ((day, False), (0, True)):
            V, C = [], []
            for i in range(n):
                a = (i / (n - 1) * 2 - 1) * g
                for j in range(m_):
                    z = z0 + (z1 - z0) * j / (m_ - 1)
                    yc, rx, rt, rd = mc(z)
                    q = .012 + ra
                    V.append((math.sin(a) * (rx + q), yc + math.cos(a) * ((rt if math.cos(a) > 0 else rd) + q), z))
                    C.append(mau(vien if vien and (i in (0, n - 1) or j in (0, m_ - 1)) else c))
            F = [[i * m_ + j, i * m_ + j + 1, (i + 1) * m_ + j + 1, (i + 1) * m_ + j] for i in range(n - 1) for j in range(m_ - 1)]
            k.them(V, [f[::-1] for f in F] if dao else F, np.array(C))
    with k.chat("vai", co=.8):
        khoac("#7c2a28", -.42, .36, 1.72, .018, "#a5823f")
    with k.chat("go-tron", co=.6):
        khoac("#5b3a25", -.24, .2, 1.35, .04)
        for z, h in ((.19, .075), (-.24, .09)):  # hai cầu yên trước sau
            k.ong("#4a2d1c", [(math.sin(a) * .2, 1.6 + math.cos(a) * (.04 + h), z + (h - .08) * -1.5) for a in np.linspace(-1.35, 1.35, 9)], .024, 8)
        for s in (1, -1):
            k.ong("#4a2f20", [(s * .30, 1.5, .02), (s * .345, 1.25, .06), (s * .37, 1.02, .1)], .013, 6)
            # dây cương từ hàm thiếc về yên
            k.ong("#4a2f20", [(s * .066, 1.87, 1.66), (s * .13, 1.86, 1.35), (s * .17, 1.84, .9), (s * .07, 1.80, .4), (s * .02, 1.77, .22)], .008, 5)
            k.ong("#4a2f20", [(s * .063, 1.87, 1.67), (s * .1, 2.02, 1.42), (s * .105, 2.2, 1.17), (s * .05, 2.33, 1.06), (0, 2.345, 1.05)], .008, 5)
        k.ong("#4a2f20", [(math.cos(a) * .078, 1.945 + math.sin(a) * .07, 1.585 + math.sin(a) * .035) for a in np.linspace(0, TAU, 17)], .009, 5)
        k.ong("#4a2f20", [(math.sin(a) * .115, 2.21 + math.cos(a) * .145, 1.17 + math.cos(a) * -.05) for a in np.linspace(-1.5, 1.5, 11)], .008, 5)
    with k.chat("dong"):
        for s in (1, -1):
            k.vanh("#b8923c", s * .37, .935, .11, .075, .01, ry=math.pi / 2, rx=math.pi / 2, canh=16, ngang=6)
            k.vanh("#b8923c", s * .068, 1.87, 1.67, .022, .005, rz=math.pi / 2, canh=12, ngang=5)


def dui_ngua(k, m, sau=False):
    """Đùi, khớp dưới ở (0, -.5, 0). sau: gối nằm giữa mẫu, đưa ra trước; bắp cẳng thon dần lùi về khớp nhượng."""
    tram = [(.15, 0, .06, .065, .07), (.06, 0, .105, .118, .125), (-.05, .016, .11, .135, .14), (-.15, .038, .096, .122, .132), (-.25, .034, .074, .086, .104), (-.34, .002, .056, .06, .076), (-.42, -.034, .046, .048, .058), (-.48, -.05, .05, .054, .062), (-.52, -.05, .046, .048, .054)] if sau else [(.15, 0, .06, .06, .07), (.06, 0, .105, .115, .12), (-.06, 0, .11, .122, .128), (-.22, -.004, .09, .1, .11), (-.38, 0, .068, .076, .074), (-.48, .004, .066, .078, .068), (-.52, .004, .056, .066, .058)]
    with k.chat("long", co=1.0):
        hoa(k, [chan(tram, 16)], 0.014, 296 if sau else 300, [(.14, 0), (-.52, 0)], muot=2, to=lambda V: to_mau(V, m, co=.3))


def cang_ngua(k, m, toi, mong="#3b302a", sau=False):
    """Cẳng: gối nổi xương, ống thon, cổ chân chúc trước, móng tròn liền. sau: đầu trên là khớp nhượng, mấu gót nhô ra sau."""
    tram = [(.055, -.05, .034, .04, .05), (.02, -.056, .051, .058, .072), (-.03, -.06, .051, .055, .066), (-.09, -.056, .042, .042, .05), (-.19, -.046, .036, .036, .043), (-.29, -.034, .037, .037, .045), (-.35, -.02, .05, .049, .059), (-.4, .004, .045, .044, .046), (-.45, .028, .058, .056, .05)] if sau else [(.05, .004, .05, .058, .052), (0, .006, .066, .076, .066), (-.07, .002, .052, .056, .056), (-.18, 0, .04, .04, .048), (-.29, 0, .04, .04, .048), (-.35, .002, .052, .05, .062), (-.4, .014, .045, .044, .046), (-.45, .03, .058, .056, .05)]
    with k.chat("long", co=1.0):
        hoa(k, [chan(tram, 14)], .009, 338 if sau else 340, [(.05, 0), (-.45, .01)], muot=2,
            to=lambda V: to_mau(V, m, [((0, -.4, 0), (.2, .24, .2), toi, .3)], co=.3))
    with k.chat("go-tron", co=.4):
        mong_ngua(k, -.56, .02, .078, .125, mong)


def tai_voi(k, c, c2):
    """Tai voi châu Á: quạt da mỏng, mép trên cuộn, thuỳ dưới nhọn dần, lượn sóng."""
    m, n = 11, 6
    vien = noi_suy([(.02, .12), (.42, .16), (.66, -.02), (.66, -.34), (.5, -.68), (.26, -.88), (.0, -.72)], 6)  # (ra ngoài, lên) tính từ gốc tai
    t = np.linspace(0, len(vien) - 1, m)
    B = np.stack([np.interp(t, np.arange(len(vien)), vien[:, q]) for q in (0, 1)], 1)
    A = np.stack([np.zeros(m), np.linspace(.08, -.55, m)], 1)
    for s in (1, -1):
        V, T = [], []
        for i in range(m):
            for j in range(n + 1):
                q = j / n
                u, v = A[i] + (B[i] - A[i]) * q
                song = .035 * math.sin(i * 1.5) * q ** 2 - .10 * q * q
                V.append((s * (.385 + u * .93), 2.44 + v, 1.13 - u * .42 + song))
                T.append(q)
        V, T = np.array(V), np.array(T)
        day = (.03 * (1 - T * .7))[:, None] * np.array([s * .4, 0, -1])
        F = [[i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j + 1, (i + 1) * (n + 1) + j] for i in range(m - 1) for j in range(n)]
        sau = [f[::-1] for f in F]
        truoc, sau = (sau, F) if s > 0 else (F, sau)  # mặt trước nhìn về +z
        W = np.concatenate([V, V + day])
        L = len(V)
        mep = [i * (n + 1) + n for i in range(m)]
        mep = [*range(n + 1), *mep[1:], *[(m - 1) * (n + 1) + j for j in range(n - 1, -1, -1)]]
        F = truoc + [[a + L for a in f] for f in sau]
        for a, b in zip(mep, mep[1:]):
            f = [a, b, b + L, a + L]
            F.append(f if s < 0 else f[::-1])
        C = np.concatenate([tron(c, c2, np.clip(T * 1.3 - .3, 0, 1)) * loang(V, .5, .12)[:, None], np.broadcast_to(mau(c), V.shape)])
        k.them(W, F, C, uv=np.concatenate([V[:, :2], V[:, :2]]))


def voi_chau_a(k, c="#857c77", banh=False, tg=5000):
    """Voi Tây Nguyên cao 2,8 m: hai bướu trán, tai nhỏ cụp, da nhăn. banh: khoác thổ cẩm và ghế bành mây."""
    T = [(2.15, -1.5, .1, .15, .3), (2.1, -1.38, .42, .4, .6), (2.0, -1.0, .72, .7, .76), (1.96, -.3, .84, .82, .84), (1.98, .3, .82, .76, .8), (2.1, .82, .62, .62, .66), (2.22, 1.15, .42, .48, .5)]
    than = loft(T, 24)
    dau = loft([(2.3, .95, .28, .3, .3), (2.34, 1.15, .4, .42, .46), (2.34, 1.42, .41, .42, .5), (2.24, 1.68, .32, .36, .38), (2.12, 1.86, .2, .24, .24)], 20)
    vo = loft([(0, 2.28, 1.6, .29, .24, .3), (0, 2.0, 1.88, .235, .2, .2), (0, 1.65, 2.02, .19, .17, .17), (0, 1.2, 2.08, .15, .14, .14), (0, .8, 2.07, .12, .11, .11), (0, .5, 2.1, .098, .09, .09), (0, .37, 2.22, .083, .08, .075), (0, .4, 2.36, .07, .065, .06), (0, .46, 2.43, .055, .05, .05)], 16, 4)
    ds = [than, dau, vo, *doi(bau((.17, 2.64, 1.38), (.21, .2, .27))), *doi(bau((.2, 1.92, 1.62), (.12, .14, .2))), *doi(bau((.42, 1.5, -.85), (.32, .62, .44))), *doi(bau((.42, 1.5, .72), (.3, .62, .36))), bau((0, 1.78, 1.5), (.13, .1, .26))]
    for z in (-.85, .75):
        ds += _ong_chan([(.46, 1.5, z, .31, .36, .38), (.46, 1.05, z + .02, .26, .29, .3), (.46, .62, z, .21, .225, .23), (.46, .3, z - .02, .215, .22, .225), (.46, .1, z, .245, .255, .25), (.46, .0, z, .245, .26, .25)], 16)
    nhan = [((0, y, 2.02 + .06 * (y < 1.7)), (.3, .02, .3), -.012) for y in np.arange(.75, 1.95, .11)]
    # xương sườn, hốc thái dương, hốc mắt, nếp da ở vai và háng
    tao = nhan + [((.36, 2.42, 1.5), (.1, .13, .1), -.05), ((.37, 2.3, 1.68), .05, -.03), ((.37, 2.36, 1.67), (.05, .02, .06), .02), ((.7, 1.8, .45), (.2, .6, .05), -.04), ((.72, 1.7, -.5), (.2, .5, .05), -.04), ((.3, 2.6, -.95), (.12, .1, .2), .04)]
    with k.chat("da-thu", co=.55):
        V, _ = hoa(k, ds, .048, tg, [(2.1, -1.5), (1.96, 0), (2.3, 1.2), (2.1, 1.85), (.4, 2.1)], muot=3, tao=tao,
            to=lambda V: to_mau(V, c, [((0, 2.0, 2.0), (.24, .6, .2), "#a08a80", .8), ((0, .1, 0), (1, .35, 2.6), "#74665a", .7), ((0, 1.1, 0), (.7, .3, .9), "#7a716c", .6)], co=.9, bien=.13))
        tai_voi(k, c, "#a58f86")
        k.ong(c, [(0, 2.25, -1.44), (0, 2.0, -1.56), (0, 1.5, -1.6), (0, 1.12, -1.57)], [.085, .06, .042, .03], 9)
    with k.chat("long"):
        tum_long(k, (0, 1.18, -1.57), (0, -1, 0), .32, .03, 16, "#2c2623", toe=.12, ru=0)
    with k.chat("men"):
        sung(k, [(.2, 2.02, 1.7), (.27, 1.78, 1.95), (.31, 1.72, 2.2), (.29, 1.8, 2.42)], [.062, .058, .046, .012], c="#d8cbb0", c2="#e6dcc4", canh=12, det=1)
    with k.chat("go-tron", co=.5):
        for s in (1, -1):
            for z in (-.85, .75):
                for j in range(3):
                    a = (j - 1) * .5
                    k.cau("#b3a48f", s * .46 + math.sin(a) * .235, .065, z + math.cos(a) * .238, .05, .06, .028, 1, xoay_=(0, a, 0))
    mat(k, .372, 2.3, 1.69, .034, huong=(1, .05, .4), c="#2a180d", mi="#5b524d", mi_day=.28)
    if not banh:
        return
    Z = np.array(T)
    n, m_ = 17, 11

    def vai_phu(ra, z0, z1, g, ham):
        V, C = [], []
        for i in range(n):
            a = (i / (n - 1) * 2 - 1) * g
            for j in range(m_):
                z = z0 + (z1 - z0) * j / (m_ - 1)
                yc, rx, rt = (np.interp(z, Z[:, 1], Z[:, q]) for q in (0, 2, 3))
                V.append((math.sin(a) * (rx + ra), yc + math.cos(a) * (rt + ra), z))
                C.append(mau(ham(abs(i - (n - 1) / 2) / ((n - 1) / 2), j)))
        F = [[i * m_ + j, i * m_ + j + 1, (i + 1) * m_ + j + 1, (i + 1) * m_ + j] for i in range(n - 1) for j in range(m_ - 1)]
        k.them(V, F, np.array(C)).them(V, [f[::-1] for f in F], np.array(C) * .7)
        return np.array(V).reshape(n, m_, 3)
    with k.chat("vai", co=1.2):
        D = ("#7a2228", "#23252c", "#c4a052", "#8e2a2c", "#e2d6ba")
        P = vai_phu(.05, -.85, .62, 1.62, lambda t, j: D[1] if t > .97 or j in (0, 10) else D[2] if .85 < t < .92 else D[4] if .68 < t < .73 else D[1] if .73 < t < .85 else D[0])
        with k.chi("gan"):  # tua rua
            for b in (0, -1):
                for t in np.linspace(0, 1, 16):
                    p = [np.interp(t, np.linspace(0, 1, m_), P[b][:, q]) for q in range(3)]
                    k.ong(D[2] if round(t * 15) % 2 else D[0], [p, (p[0] * 1.01, p[1] - .13, p[2])], [.02, .035], 4)
    with k.chat("go-tron"):  # ghế bành: khung gỗ, thành mây
        for x in (-.46, .46):
            k.hop("#5a3a24", x, 2.9, -.1, .07, .1, 1.25, vat=.008)
            for z in (-.7, .5):
                k.hop("#5a3a24", x, 3.1, z, .06, .5, .06, vat=.006)
            for y in (3.12, 3.33):
                k.hop("#6d4629", x, y, -.1, .045, .045, 1.26, vat=.006)
        for z in (-.7, .5):
            k.hop("#5a3a24", 0, 2.9, z, .92, .09, .07, vat=.008)
        k.hop("#6d4629", 0, 3.35, -.7, .95, .05, .05, vat=.006).hop("#7a5232", 0, 2.96, -.1, .9, .03, 1.2, vat=.004)
        for s in (1, -1):
            k.ong("#8a6a44", [(s * .46, 2.88, -.1), (s * .8, 2.35, -.12), (s * .88, 1.8, -.12)], .022, 6)
    with k.chat("tranh", co=.35):
        for x in (-.46, .46):
            k.hop("#a88350", x, 3.1, -.1, .02, .36, 1.14, vat=.002)
        k.hop("#a88350", 0, 3.1, -.7, .86, .42, .02, vat=.002)
    with k.chat("vai"):
        k.hop("#8a3030", 0, 3.0, -.1, .8, .07, 1.1, vat=.03)


def tuan_loc_bay(k):
    """Tuần lộc đang phi: chân trước co, chân sau đạp, gạc nhiều nhánh, ức trắng xám."""
    N, S = "#7d634c", "#cbbda8"
    than = loft([(1.13, -.66, .03, .03, .05), (1.11, -.6, .1, .08, .14), (1.06, -.4, .175, .155, .2), (1.02, -.05, .185, .17, .22), (1.03, .25, .185, .185, .25), (1.1, .45, .15, .19, .23), (1.27, .6, .105, .15, .17), (1.44, .69, .085, .11, .12), (1.58, .74, .075, .08, .09), (1.63, .76, .05, .04, .05)], 20)
    dau = loft([(1.6, .62, .04, .04, .05), (1.61, .72, .088, .07, .09), (1.585, .84, .08, .065, .085), (1.53, .98, .055, .047, .06), (1.49, 1.09, .052, .042, .05), (1.47, 1.16, .036, .028, .036)])
    ds = [than, dau, *doi(bau((.1, .98, -.42), (.09, .2, .19))), *doi(bau((.1, 1.02, .34), (.085, .23, .15)))]
    ds += _ong_chan([(.12, .98, .38, .07, .1, .11), (.14, .78, .55, .05, .062, .062), (.145, .66, .76, .037, .04, .04), (.145, .63, .82, .034, .037, .036), (.145, .5, .77, .022, .023, .023), (.145, .37, .7, .025, .025, .026), (.145, .34, .69, .022, .022, .022)])
    ds += _ong_chan([(.12, 1.0, -.42, .085, .15, .14), (.14, .8, -.52, .06, .08, .08), (.145, .68, -.72, .036, .04, .046), (.145, .61, -.82, .028, .03, .033), (.145, .48, -.92, .022, .023, .024), (.145, .37, -1.0, .025, .025, .026), (.145, .34, -1.02, .022, .022, .022)])
    with k.chat("long", co=.8):
        hoa(k, ds, .0135, 3600, [(1.12, -.65), (1.02, 0), (1.15, .5), (1.6, .72), (1.48, 1.15)], muot=3,
            to=lambda V: to_mau(V, N, [((0, .84, 0), (.13, .09, .5), S, .4), ((0, 1.2, .62), (.12, .24, .12), S, .4), ((0, 1.1, -.68), (.08, .1, .08), "#e6ddcd", .3), ((.145, .45, .72), (.05, .16, .2), "#56432f", .4), ((.145, .45, -.95), (.05, .18, .2), "#56432f", .4), ((0, 1.47, 1.14), (.07, .05, .06), S, .4)], co=.3, bien=.12),
            tao=[((.075, 1.6, .85), .022, -.014), ((.075, 1.628, .85), (.02, .012, .03), .008), ((.035, 1.49, 1.14), .012, -.01)])
        tai(k, (.075, 1.655, .7), (.2, 1.7, .66), .075, huong=(.2, 0, 1), c=N, c2=S, vong=.9, day=.006)
        tum_long(k, (0, 1.2, .66), (0, -1, .15), .17, .07, 24, S, toe=.15, ru=.1)
        tum_long(k, (0, 1.14, -.65), (0, -.1, -1), .15, .035, 22, "#ece4d6", toe=.2, ru=.3)
    with k.chat("go-tron", co=.4):
        for x in (.145, -.145):
            for (y, z, rx) in ((.34, .69, -.45), (.34, -1.02, -1.0)):
                with k.tai(x, y, z, rx=-rx):
                    mong_che(k, -.075, .0, .032, .075)
        for s in (1, -1):
            P = noi_suy([(.045 * s, 1.67, .73), (.13 * s, 1.8, .64), (.25 * s, 1.97, .58), (.3 * s, 2.14, .66), (.27 * s, 2.3, .78)], 4)
            c1, c2 = "#8d7558", "#cdbd9f"
            k.ong(c1, P, np.linspace(.026, .009, len(P)), 9, c2=c2)
            for j, d, l in ((2, (.0, .35, 1), .2), (5, (.1, .3, 1), .2), (8, (.7, .75, -.5), .17), (11, (.75, .5, .1), .15), (13, (-.35, .9, .1), .15)):
                d = np.array(d) * (s, 1, 1)
                d = d / np.linalg.norm(d) * l
                k.ong(c1, [P[j], P[j] + d * .5 + (0, -.012, 0), P[j] + d + (0, .03, 0)], [.017, .013, .004], 7, c2=c2)
    mat(k, .073, 1.602, .857, .0145, huong=(1, .1, .45))
    with k.o("sang"):
        k.cau("#d8342c", 0, 1.487, 1.18, .04, .036, .032, 3)
    with k.chat("vai", co=.4):
        k.vanh("#8f2422", 0, 1.33, .63, .125, .016, rx=.45, canh=24, ngang=7)
    with k.chat("vang"):
        for i in range(7):
            a = (i / 6 - .5) * 2.4
            k.cau("#d6ab45", math.sin(a) * .14, 1.315 - math.cos(a) * .065, .635 + math.cos(a) * .128, .019, muc=1)


def tho_ngoi(k, c="#efece6", tg=4600):
    """Thỏ trắng ngồi, tai dựng."""
    than = loft([(.3, -.43, .05, .04, .06), (.33, -.37, .16, .15, .2), (.36, -.2, .225, .22, .32), (.38, 0, .205, .2, .3), (.44, .13, .155, .17, .25), (.57, .17, .12, .13, .16), (.66, .16, .1, .1, .11)], 20)
    dau = loft([(.74, .02, .05, .05, .05), (.75, .09, .115, .1, .115), (.735, .2, .13, .108, .125), (.7, .31, .1, .082, .092), (.675, .385, .062, .05, .058), (.665, .42, .034, .028, .034)])
    ds = [than, dau, *doi(bau((.17, .25, -.17), (.115, .21, .24), (-.15, 0, 0))), *doi(bau((.215, .055, .03), (.058, .055, .2))), *doi(bau((.045, .672, .37), (.045, .042, .05))), *_ong_chan([(.09, .38, .13, .07, .08, .08), (.085, .2, .2, .046, .05, .05), (.08, .07, .23, .042, .045, .045), (.08, .045, .24, .04, .045, .045)]), *doi(bau((.08, .04, .265), (.046, .04, .075)))]
    with k.chat("long", co=.5):
        hoa(k, ds, .013, tg, [(.32, -.42), (.38, 0), (.6, .16), (.73, .15), (.67, .41)], muot=3, to=lambda V: to_mau(V, c, [((0, .1, 0), (.3, .1, .4), "#d8d0c4", .6), ((0, .69, .42), (.03, .02, .02), "#e0b4ac", .5)], bien=.05),
            tao=[((.112, .755, .25), .035, -.02), ((.115, .79, .24), (.03, .015, .04), .01), ((0, .66, .42), (.006, .03, .03), -.008), ((.2, .3, .08), (.08, .16, .03), -.02)])
        tai(k, (.05, .83, .1), (.15, 1.235, -.02), .12, huong=(.35, .1, 1), c=c, c2="#dba99f", vong=1.15, day=.012, sau=.35, dot=9)
        tum_long(k, (0, .27, -.41), (0, .35, -1), .11, .09, 60, "#f7f5f0", toe=.55, ru=.1)
    mat(k, .113, .752, .252, .024, huong=(1, .08, .45), c="#7d1a1f", mi="#c79a92")
    with k.chat("son"):
        k.cau("#d38f88", 0, .688, .435, .014, .01, .008, 2)
    rau(k, .05, .675, .4, .16, 5, day=.0014)


def nghe_con(k, nen="#7a6a5e"):
    """Nghé (trâu con) đứng cao 1,3 m không chân; khớp chân ở y = .48. Đầu to, mông gầy, sừng mới nhú."""
    than = loft([(.87, -.58, .03, .03, .05), (.85, -.53, .1, .07, .14), (.8, -.38, .17, .14, .22), (.77, -.15, .2, .155, .235), (.77, .08, .2, .165, .24), (.81, .28, .16, .16, .23), (.88, .42, .11, .13, .18), (.98, .49, .092, .1, .13)], 20)
    dau = loft([(1.07, .42, .05, .05, .06), (1.075, .5, .1, .075, .11), (1.04, .6, .1, .072, .11), (.98, .71, .084, .058, .08), (.93, .79, .09, .054, .066), (.897, .845, .075, .04, .048)])
    ds = [than, dau, *doi(bau((.1, .72, -.36), (.09, .21, .15))), *doi(bau((.155, .545, -.355), (.079, .175, .115))), *doi(bau((.11, .74, .255), (.08, .22, .12))), *doi(bau((.155, .545, .25), (.076, .17, .1)))]
    with k.chat("long", co=.8):
        hoa(k, ds, .0135, 3600, [(.86, -.57), (.77, 0), (.9, .43), (1.07, .5), (.9, .84)], muot=3,
            to=lambda V: to_mau(V, nen, [((0, .9, .86), (.09, .07, .08), "#3c3430", .35), ((0, .55, 0), (.18, .08, .45), "#a08f80", .5), ((0, .75, .45), (.08, .05, .07), "#c9b8a4", .4), ((.09, 1.07, .62), (.04, .04, .05), "#a18e7e", .5)], co=.25, bien=.14),
            tao=[((.093, 1.065, .62), .024, -.015), ((.093, 1.095, .615), (.024, .012, .03), .009), ((.03, .915, .84), .013, -.012), ((.05, .88, .78), (.03, .006, .07), -.006), ((.18, .74, -.24), (.06, .12, .05), -.02)] + [((.2, .77, z), (.08, .12, .016), -.008) for z in np.arange(-.1, .16, .06)])
        tai(k, (.095, 1.075, .5), (.375, 1.05, .45), .13, huong=(.1, -.1, 1), c=nen, c2="#b79c8e", vong=.95, day=.01, sau=.3)
        with k.chi("gan"):
            tum_long(k, (0, .94, .3), (0, .3, -1), .09, .05, 30, "#5d4c40", toe=.35)
    with k.chat("go-tron", co=.4):
        sung(k, [(.06, 1.13, .49), (.12, 1.18, .455), (.15, 1.255, .425)], [.034, .027, .008], c="#6d6058", c2="#38322f", det=.85)
    mat(k, .092, 1.067, .625, .0175, huong=(1, .1, .45), c="#1c110b")
    with k.chat("vai", co=.3):  # dây chão đeo mõ gỗ
        k.vanh("#a5854f", 0, .925, .452, .148, .011, rx=.62, canh=24, ngang=6)
    with k.chat("go-tron", co=.4):
        k.hop("#7a5433", 0, .79, .60, .075, .085, .05, vat=.012)


def long_con(k, o_="#6f7f4c", toi="#46552f", bung="#cfc39a"):
    """Khủng long con đứng hai chân, không chân sau và đuôi; da sần như bò sát, gai lưng, mống mắt hổ phách."""
    than = loft([(.46, -.33, .09, .09, .1), (.455, -.22, .135, .12, .15), (.47, -.08, .16, .14, .18), (.53, .05, .15, .13, .17), (.62, .13, .11, .11, .13), (.73, .155, .08, .08, .09), (.82, .14, .075, .07, .08)], 20)
    dau = loft([(.875, .0, .05, .04, .05), (.89, .07, .098, .07, .08), (.885, .17, .105, .068, .08), (.855, .28, .08, .048, .062), (.84, .37, .066, .038, .05), (.83, .42, .038, .024, .034)])
    ds = [than, dau, *doi(bau((.115, .38, -.14), (.085, .15, .14))), *doi(bau((.075, .94, .16), (.026, .02, .055))),
          *_ong_chan([(.12, .58, .1, .045, .05, .05), (.175, .5, .14, .032, .034, .034), (.19, .47, .21, .022, .024, .024), (.18, .455, .27, .024, .018, .018)], 10)]

    def to(V):
        C = to_mau(V, o_, [((0, .4, .1), (.11, .24, .14), bung, .3), ((0, .66, .24), (.07, .14, .07), bung, .3), ((0, .8, .3), (.08, .028, .2), bung, .3)], co=.2, bien=.14)
        x, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]
        v = np.clip(np.sin((y - z) * 42 + np.sin(x * 40) * .8) * 2 - .5, 0, 1) * np.clip((y * .55 - z + .02 - .12) / .1, 0, 1)
        return C * (1 - v[:, None] * .7) + mau(toi) * v[:, None] * .7
    with k.chat("da-thu", co=.28):
        hoa(k, ds, .0125, 3400, [(.46, -.32), (.47, -.08), (.62, .13), (.85, .1), (.84, .41)], muot=3, to=to,
            tao=[((.098, .905, .195), .026, -.012), ((.03, .862, .405), .011, -.008), ((.075, .828, .3), (.03, .006, .12), -.009), ((.1, .85, .1), (.03, .04, .03), .008)])
    with k.chat("go-tron", co=.3):
        P = noi_suy([(.945, .02), (.86, .045), (.72, .06), (.64, -.0), (.595, -.12), (.555, -.27)], 2)
        for i, (y, z) in enumerate(P):  # gai lưng nhỏ dần
            h = .045 * math.sin(math.pi * (i + 1.5) / (len(P) + 2)) + .015
            t = P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]
            n = np.array([-t[1], t[0]]) / np.hypot(*t) * -1
            n = n if n[1] < .1 else -n
            k.ong("#5b5136", [(0, y - n[0] * .015, z - n[1] * .015), (0, y + n[0] * h, z + n[1] * h - .012)], [.02, .002], 6, c2="#a08d5e", det=.6)
        for s in (1, -1):
            for j in (-1, 0, 1):
                k.ong("#3a332a", [(s * (.18 + j * .014), .45, .28), (s * (.18 + j * .02), .43, .315), (s * (.18 + j * .02), .405, .32)], [.009, .006, .001], 5)
    with k.chat("men"), k.chi("gan"):  # răng nhỏ
        for s in (1, -1):
            for i in range(7):
                k.ong("#e5dcc4", [(s * (.071 - .0022 * i - .00035 * i * i), .834, .285 + i * .017), (s * (.071 - .0022 * i - .00035 * i * i), .817, .288 + i * .017)], [.004, .0008], 4)
    mat(k, .099, .908, .2, .0195, huong=(1, .1, .5), con="#c08a2a", mi="#4a4a30", mi_day=.25)


def chan_long(k, o_="#6f7f4c", bung="#cfc39a"):
    ds = [chan([(.12, -.01, .05, .06, .06), (.04, 0, .085, .11, .1), (-.06, .02, .07, .085, .08), (-.13, .015, .042, .05, .05), (-.2, -.015, .032, .034, .036), (-.265, 0, .036, .04, .036)], 14), bau((0, -.27, .03), (.05, .028, .06))]
    for a in (-.55, 0, .55):
        ds += [bau((math.sin(a) * .085, -.278, .03 + math.cos(a) * .085), (.02, .02, .055), (0, a, 0), 2)]
    with k.chat("da-thu", co=.28):
        hoa(k, ds, .0085, 800, [(.12, 0), (-.3, 0)], muot=3, to=lambda V: to_mau(V, o_, [((0, -.3, .05), (.12, .03, .15), bung, .5)], co=.15, bien=.15))
    with k.chat("go-tron", co=.3):
        for a in (-.55, 0, .55):
            d = np.array([math.sin(a), 0, math.cos(a)])
            k.ong("#3a332a", [d * .13 + (0, -.272, .03), d * .155 + (0, -.278, .03), d * .175 + (0, -.296, .03)], [.014, .01, .002], 6)


def duoi_long_con(k, o_="#6f7f4c", toi="#46552f", bung="#cfc39a"):
    P = [(0, .0, .06, .1, .1, .115), (0, -.03, -.06, .09, .09, .095), (0, -.055, -.18, .066, .066, .066), (0, -.05, -.31, .04, .042, .04), (0, .0, -.41, .02, .022, .02), (0, .06, -.48, .005, .006, .006)]
    V, F = loft(P, 16, 4)
    V[:, 2] = np.minimum(V[:, 2], .06)
    v = np.clip(np.sin(V[:, 2] * 55) * 2 - .5, 0, 1) * np.clip((V[:, 1] + .08 - V[:, 2] * -.05) / .06, 0, 1)
    C = to_mau(V, o_, [((0, -.13, -.08), (.07, .06, .3), bung, .4)], co=.15, bien=.12) * (1 - v[:, None] * .7) + mau(toi) * v[:, None] * .7
    uv, cv = uv_truc(V, [(.0, .06), (-.05, -.2), (.06, -.48)])
    with k.chat("da-thu", co=.28):
        k.them(V, F, C, uv=uv, vong=cv)
    with k.chat("go-tron", co=.3):
        for i in range(8):
            z = .0 - i * .052
            y = np.interp(-z, [0, .06, .18, .31, .41], [.085, .055, .008, -.01, .02])
            h = .05 - i * .0045
            k.ong("#5b5136", [(0, y - .012, z), (0, y + h, z - h * .6)], [.017 - i * .0012, .002], 6, c2="#a08d5e", det=.6)


# ===== MÂY, KHỐI TIỆN BẢN XA =====
def may_bong(k, thuy, tg, tg_xa, voxel, day, hop=None, hat_=1, bup=22, san=None, con=4):
    """Mây tích: các thuỳ lớn [(tâm, bán kính)] đội búp súp lơ nhỏ dần, đáy phẳng ở y = day, trên trắng ấm dưới xám xanh.

    hop: (thấp nhất, cao nhất) để nắn đúng cỡ cũ. san: hàm nhận V trả về y mới, dùng khi mặt mây là chỗ đứng."""
    from mathutils.kdtree import KDTree
    r_ = np.random.default_rng(hat_)
    T0, R0 = np.array([c for c, _ in thuy], float), np.array([r for _, r in thuy], float)
    ds = [(c, r) for c, r in zip(T0, R0)]
    to_ = list(ds)  # bản xa chỉ có thuỳ và búp vừa, là mịn hơn: rút từ bản đủ búp con thì thành cụm gai
    for i, (c, r) in enumerate(zip(T0, R0)):
        for q in range(bup):  # búp vừa: càng lên cao càng nhỏ và dày
            u = -.25 + 1.22 * (q + .5) / bup
            b, e = q * 2.39996 + i, math.asin(min(u, .99))
            d = np.array((math.cos(b) * math.cos(e), math.sin(e), math.sin(b) * math.cos(e)))
            p = c + d * r * .9
            if any(j != i and (((p - T0[j]) / R0[j]) ** 2).sum() < .62 for j in range(len(T0))):
                continue  # chìm trong thuỳ khác
            g = r.min() * r_.uniform(.34, .56) * (1.12 - .35 * max(u, 0))
            ds.append((p, np.full(3, g)))
            to_.append(ds[-1])
            for w in range(con):  # búp con quanh mặt ngoài
                n = d * .9 + r_.normal(0, .6, 3)
                n /= np.linalg.norm(n)
                ds.append((p + n * g * .85, np.full(3, g * r_.uniform(.36, .58))))
    khung = None
    for noi, khoi, o_, la_, so in (("gan", ds, voxel, 1, tg), ("xa", to_, voxel * 1.6, 6, tg_xa)):
        P, F, dem = [], [], 0
        for c, r in khoi:
            v, f = bau(c, r, muc=2)
            P.append(v); F += [[b + dem for b in m] for m in f]; dem += len(v)
        V, F = _tam(np.concatenate(P), F, ("REMESH", {"mode": "VOXEL", "voxel_size": o_}), ("SMOOTH", {"factor": .5, "iterations": la_}))
        V[:, 1] = np.where(V[:, 1] < day, day + (V[:, 1] - day) * .12, V[:, 1])
        if san:
            V[:, 1] = san(V)
        # khe giữa các búp tính trên lưới mịn: càng nằm sâu dưới mặt của lưới đã là phẳng thì càng tối
        N = phap_tuyen(V, F)
        A = np.array([(f[a], f[(a + 1) % len(f)]) for f in F for a in range(len(f))])
        dem_ = np.maximum(np.bincount(A[:, 0], minlength=len(V)), 1)[:, None]
        W, Nm = V, N
        for _ in range(14):
            T = np.zeros_like(V); np.add.at(T, A[:, 0], W[A[:, 1]]); W = T / dem_
            T = np.zeros_like(V); np.add.at(T, A[:, 0], Nm[A[:, 1]]); Nm = T / dem_
        lom = ((W - V) * N).sum(1)
        lom = np.clip(lom / (np.percentile(np.abs(lom), 90) + 1e-9), -1, 1)
        cao = np.clip((V[:, 1] - V[:, 1].min()) / np.ptp(V[:, 1]), 0, 1)
        s = np.clip(.52 * cao + .34 * (Nm[:, 1] * .5 + .5) + .10 * N[:, 0] + .10 - .24 * lom, 0, 1)
        s = s * s * (3 - 2 * s)
        C = np.where(s[:, None] < .5, tron("#4d5f78", "#a3adbb", s * 2), tron("#a3adbb", "#e9e6e0", s * 2 - 1))
        cay = KDTree(len(V))
        for q, v in enumerate(V):
            cay.insert(v, q)
        cay.balance()
        V, F = _tam(V, F, ("DECIMATE", {"ratio": min(1, so / sum(len(f) - 2 for f in F)), "use_collapse_triangulate": True}))
        F = list({tuple(sorted(f)): f for f in F}.values())  # rút lưới đôi khi để lại hai mặt trùng đỉnh
        gan_ = [cay.find(v)[1] for v in V]
        if noi == "xa":  # là lại sau khi rút cho hết gai
            V, _ = _tam(V, F, ("SMOOTH", {"factor": .5, "iterations": 2}))
        C, N2 = C[gan_], phap_tuyen(V, F) * .6 + Nm[gan_] * .4 + np.array((0, .1, 0))  # pháp tuyến ngả theo khối lớn: bóng đổ mềm
        khung = khung or (V.min(0), V.max(0))
        if hop is not None:
            lo, hi = khung
            V = np.array(hop[0], float) + (V - lo) / (hi - lo) * (np.array(hop[1], float) - hop[0])
        with k.chat("phang"), k.chi(noi):
            k.them(V, F, C, N2 / np.linalg.norm(N2, axis=1, keepdims=True))
    k.may_xa = V, C, voxel * 1.6
    return k


def may_sach(k, ob):
    """Gọi sau k.xong: bản xa của mây nằm lọt trong bản gần nên bị tính bóng khe thành nâu; trả lại màu gốc."""
    from mathutils.kdtree import KDTree
    V, C, tam_ = k.may_xa
    cay = KDTree(len(V))
    for q, v in enumerate(V):
        cay.insert((v[0], -v[2], v[1]), q)
    cay.balance()
    me = bpy.data.meshes[ob["ban_xa"]]
    mau_ = me.color_attributes["Mau"].data
    for i, v in enumerate(me.vertices):
        _, q, xa_ = cay.find(v.co)
        if xa_ < tam_:
            mau_[i].color = (*C[q], 1)


def tien_tho(k, c, vong, n=20, tam=(0, 0)):
    """Tiện tròn dựng thẳng bằng lưới, để bản xa giữ nguyên số cạnh (k.tien thì bị rút cạnh, đĩa thành khối vuông).

    vong = [(y, r)] từ dưới lên hoặc từ ngoài vào; c một màu hay danh sách màu từng vòng."""
    m, a = len(vong), np.arange(n) * TAU / n
    V = np.concatenate([np.c_[tam[0] + np.sin(a) * r, 0 * a + y, tam[1] + np.cos(a) * r] for y, r in vong])
    C = np.repeat(np.array([mau(q) for q in (c if isinstance(c, (list, tuple)) else [c] * m)]), n, 0)
    F = []
    for i in range(m - 1):
        for j in range(n):
            p, q = i * n + j, i * n + (j + 1) % n
            f = [p, q, q + n, p + n]
            if vong[i][1] < 1e-4:
                f = [p, q + n, p + n]
            elif vong[i + 1][1] < 1e-4:
                f = [p, q, p + n]
            F.append(f)
    return k.them(V, F, C)
