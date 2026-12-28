"""Đồ nghề dựng con vật nguyên con, có xương và động tác. Các script thu_*.py, chim.py, duoi_nuoc_moi.py gọi file này.

Hình: hệ trục của thu_vien (x ngang, y lên, z ra trước mặt), mét. Khối thân, chân, cổ hoà thành MỘT tấm da liền (con_vat.hoa),
trọng số xương tự tính theo khoảng cách tới từng xương nên khớp gập không hở mí.
Động tác: trục Blender, mặt nhìn về -Y. p.xoay(xương, x, y, z): x > 0 là cúi xuống, z > 0 là quay sang trái (phía +x), y là nghiêng.

    t = Thu("bo-vang", "dong-vat/lang-que")
    t.xuong_song([...]); t.them_chan(...)      khai xương trước
    t.da(ds, luoi, tg, truc, to, tao)          da liền
    t.mat(...); t.tai(...); t.ham(...)         đầu
    t.dien("Di", ham, số khung); t.xong()
"""
import json
import sys
from pathlib import Path

GOC_SCRIPT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(Path(__file__).resolve().parent), str(GOC_SCRIPT), str(GOC_SCRIPT / "lang-mua-hoi")]
import bpy  # noqa: E402,F401
from tao_dan_lang_que import (HAI_BEN, Khoi, Matrix, NhanVatThat, Vector, chuoi, chop_mat, cos, cv, hai_ben, kho, len_xuong, ma_mau, muot, np, pi, sin, tau, tv)  # noqa: E402,F401
from khai import khai  # noqa: E402
from con_vat import bau, doi, loft, noi_suy, to_mau  # noqa: E402,F401


def _bl(p):
    return (p[0], -p[2], p[1])


class Thu(NhanVatThat):
    def __init__(self, ten, cho, bo="thu-moi", ti_le=1.0):
        self.ma, self.cho_, self.bo_ = ten, cho, bo
        super().__init__(ten, f"{bo}/{ten}", ti_le)
        self.k = Khoi(ten)
        self.k.bam_bui = 0
        self.X, self.chan, self.mem = {}, [], .16
        self.moi = None
        self.X["goc"] = ((0, .02, 0), (0, .02, .1), None, None)

    # ----- xương -----
    def them_xuong(self, ten, a, b, cha, r=None):
        """a, b: gốc và ngọn (x, y, z). r: bán kính phần thịt quanh xương, hoặc (ở gốc, ở ngọn); None: xương không kéo da (tai, mắt, hàm)."""
        self.X[ten] = (tuple(map(float, a)), tuple(map(float, b)), cha, None if r is None else (r, r) if np.isscalar(r) else r)
        return ten

    def xuong_song(self, ds):
        """ds: [(tên, gốc, ngọn, cha, r), ...]"""
        for d in ds:
            self.them_xuong(*d)

    def them_chan(self, ten, P, cha, r, truoc=True):
        """Một cặp chân. P: 5 điểm bên trái [khớp trên, khuỷu/gối, cổ chân/nhượng, khớp ngón, mũi chân], r: 5 bán kính.

        truoc: True thì khớp thứ hai chĩa ra sau (khuỷu tay), False thì chĩa ra trước (đầu gối chân sau, chân chim)."""
        for s, n in HAI_BEN:
            q = [(s * a, b, c) for a, b, c in P]
            tr = cha
            for i, b in enumerate(("dui", "cang", "ong", "ban")):
                tr = self.them_xuong(f"{ten}_{b}_{n}", q[i], q[i + 1], tr, (r[i], r[i + 1]))
            self.chan.append(dict(ten=ten, ben=n, s=s, P=[Vector(_bl(a)) for a in q], huong=(0, 1, 0) if truoc else (0, -1, 0), truoc=truoc))

    def trong_so(self, V, chi=None, bo=()):
        """Trọng số mềm theo khoảng cách (đã chia bán kính) tới từng xương; tối đa bốn xương mỗi đỉnh."""
        V = np.asarray(V, float)
        ten, D = [], []
        for b, (a, c, _, r) in self.X.items():
            if r is None or (chi and not b.startswith(tuple(chi))) or (bo and b.startswith(tuple(bo))):
                continue
            a, c = np.array(a), np.array(c)
            t = np.clip((V - a) @ (c - a) / max(1e-9, (c - a) @ (c - a)), 0, 1)
            d = np.linalg.norm(V - a - t[:, None] * (c - a), axis=1) / (r[0] + (r[1] - r[0]) * t)
            if b[-2:] in ("_T", "_P"):  # chân bên này không kéo da bên kia
                d = d + 4 * np.maximum(0, -V[:, 0] * (1 if b[-1] == "T" else -1) / max(r) + .1)
            ten.append(b), D.append(d)
        D = np.stack(D, 1)
        W = np.exp(-(D - D.min(1, keepdims=True)) / self.mem)
        W[W < np.sort(W, 1)[:, -min(4, W.shape[1])][:, None]] = 0
        W[W < .03] = 0
        W /= W.sum(1, keepdims=True)
        w = {b: W[:, i] for i, b in enumerate(ten) if W[:, i].any()}
        if self.moi and "dau" in w and not chi:  # da dưới khoé miệng thuộc hàm dưới
            a, b, mem = np.array(self.moi[0]), np.array(self.moi[1]), self.moi[2]
            h = (b - a) / np.linalg.norm(b - a)
            q = (V[:, 1:] - a)
            doc, cao = q @ h, q @ np.array([h[1], -h[0]]) * (1 if h[1] > 0 else -1)
            m = len_xuong(0, mem, -cao) * len_xuong(-.3 * mem, 3 * mem, doc) * w["dau"]
            w["ham"], w["dau"] = m, w["dau"] - m
        return w

    def quanh(self, *chi):
        """Hàm trọng số chỉ xét các xương có tên bắt đầu bằng `chi`; dùng với k.theo(...) cho lông, bờm, đuôi."""
        return lambda V: self.trong_so(V, chi)

    # ----- hình -----
    def da(self, ds, luoi, tg, truc, to="#ffffff", tao=(), muot=4, chat="long", co=.8, sau=None):
        with self.k.chat(chat, co=co), self.k.theo(self.trong_so):
            return cv.hoa(self.k, ds, luoi, tg, truc, to=to, tao=tao, muot=muot, sau=sau)

    def mat(self, x, y, z, r, mi_xuong=True, **kw):
        """Đôi mắt chớp được. Tham số như con_vat.mat."""
        with self.k.theo(hai_ben("mat")):
            cv.mat(self.k, x, y, z, r, **kw)
        for s, n in HAI_BEN:
            self.them_xuong(f"mat_{n}", (s * x, y, z), (s * x, y + r * 1.5, z), "dau")

    def tai(self, goc, ngon, rong, goc_co=.25, chat="long", **kw):
        """Đôi tai vẫy được. goc_co: phần chân tai còn dính đầu."""
        x0, x1 = goc[0], goc[0] + (ngon[0] - goc[0]) * goc_co
        if x1 - x0 > .15 * rong:
            w = hai_ben("tai", (x0, x1, "dau"))
        else:  # tai dựng đứng: chuyển theo chiều cao
            y0, y1 = goc[1], goc[1] + (ngon[1] - goc[1]) * goc_co
            w = lambda V: (lambda q: {"tai_T": q * (V[:, 0] > 0), "tai_P": q * (V[:, 0] <= 0), "dau": 1 - q})(len_xuong(y0, y1, V[:, 1]))
        with self.k.theo(w), self.k.chat(chat, co=.8):
            cv.tai(self.k, goc, ngon, rong, **kw)
        for s, n in HAI_BEN:
            self.them_xuong(f"tai_{n}", (s * goc[0], *goc[1:]), (s * ngon[0], *ngon[1:]), "dau")

    def ham_lien(self, goc, mep, mem):
        """Hàm dưới liền da, để nhai (thú ăn cỏ, chim không cần). Gọi TRƯỚC da(). goc, mep: (y, z) khớp hàm và khoé môi trước; mem: bề dày vùng chuyển.

        Nhớ kẻ khe miệng dọc đường goc-mep bằng `tao` và một mảng tô sẫm."""
        self.moi = (goc, mep, mem)
        self.them_xuong("ham", (0, *goc), (0, *mep), "dau")

    def ham(self, tram, mau_, goc, chat="long", trong="#7a3a38"):
        """Hàm dưới rời, há to được (thú dữ gầm, chó sủa); đầu phải chừa chỗ, hàm phải thon dần vào trong đầu ở phía khớp. tram như loft: (y, z, rong, tren, duoi) từ góc hàm ra cằm; goc: (y, z) của khớp hàm."""
        with self.k.theo("ham"), self.k.chat(chat, co=.6):
            V, F = loft(tram, 12, 2)
            t = np.array(tram)
            q = len_xuong(.001, .005, V[:, 1] - np.interp(V[:, 2], t[:, 1], t[:, 0]))[:, None]
            self.k.them(V, F, ma_mau(mau_) * (1 - q) + ma_mau(trong) * q, uv=V[:, [0, 2]])
        self.them_xuong("ham", (0, *goc), (0, tram[-1][0], tram[-1][1]), "dau")

    def chuoi_xuong(self, ten, P, cha, r, so=None):
        """Chuỗi xương dọc đường P (đuôi, cổ dài, thân cá): tạo ten_1, ten_2... Trả về số đốt. r: bán kính từng điểm chia hoặc một số."""
        P = noi_suy(np.array(P, float), 6)
        d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
        so = so or 3
        Q = np.stack([np.interp(np.linspace(0, d[-1], so + 1), d, P[:, i]) for i in range(3)], 1)
        R = np.interp(np.linspace(0, 1, so + 1), np.linspace(0, 1, len(np.atleast_1d(r))), np.atleast_1d(r))
        for i in range(so):
            cha = self.them_xuong(f"{ten}_{i + 1}", Q[i], Q[i + 1], cha, (max(R[i], 1e-3), max(R[i + 1], 1e-3)))
        return so

    # ----- động tác -----
    def dat_chan(self, p, c, dx=0, dy=0, dz=0, g3=0.0, g4=0.0):
        """Đặt mũi chân c lệch (dx, dy, dz) so với lúc đứng (trục Blender, dy âm là ra trước).

        g3: ống chân ngả (dương: đầu trên ngả ra trước). g4: bàn chân nhấc gót (dương)."""
        A, B, C, D, E = c["P"]
        E2 = E + Vector((dx, dy, dz))
        D2 = E2 - Matrix.Rotation(g4, 3, "X") @ (E - D)
        C2 = D2 - Matrix.Rotation(g3, 3, "X") @ (D - C)
        n, t = c["ben"], c["ten"]
        p.voi(f"{t}_dui_{n}", f"{t}_cang_{n}", C2 / 1, c["huong"])
        p.huong(f"{t}_ong_{n}", g3)
        p.huong(f"{t}_ban_{n}", g4)

    def dung_yen(self, p, bo=()):
        """Giữ bốn bàn chân dính đất trong lúc thân nhún, cúi."""
        for c in self.chan:
            if c["ten"] not in bo:
                self.dat_chan(p, c)

    def buoc(self, p, t, sai, nhac, nhun=.015, le=None, dat=.62, gap=(.9, .55), nga=.28, got=.5):
        """Bước đi. sai: nửa bước (m), số hoặc (trước, sau). nhac: nhấc chân (m). le: pha của (trước T, trước P, sau T, sau P).

        dat: phần thời gian chân chạm đất. gap: ống chân gập khi nhấc (chân trước, chân sau). nga: ống chân ngả ở đầu và cuối bước."""
        hai = len(self.chan) == 2
        le = le or ((0, .5) if hai else (0, .5, .25, .75) if dat > .5 else (0, .5, .5, 0))
        p.doi("goc", z=p.d.get("goc", Vector()).z - nhun + nhun * .6 * cos(2 * tau * t))
        for c, l in zip(self.chan, le):
            f = (t + l) % 1
            sa = sai if np.isscalar(sai) else sai[0 if c["truoc"] else 1]
            gp = gap[0 if c["truoc"] else 1]
            if f < dat:
                u = f / dat
                self.dat_chan(p, c, 0, -sa + 2 * sa * u, 0, -nga + 2 * nga * u, got * muot(.72, 1, u))
            else:
                u = (f - dat) / (1 - dat)
                m = muot(0, 1, u)
                self.dat_chan(p, c, 0, sa - 2 * sa * m, nhac * sin(pi * u) ** .9, nga - 2 * nga * m + gp * sin(pi * min(1, u * 1.15)) ** 1.2, got * (1 - m) + (.7 * gp) * sin(pi * u) * (1 - u))

    def duoi_vay(self, p, t, so, bien, ten="duoi", nang=0.0, tre=.7):
        """Đuôi vẫy ngang như sóng. so: số đốt; bien: biên độ; t: pha (số vòng)."""
        for i in range(so):
            p.xoay(f"{ten}_{i + 1}", nang * (i == 0), bien * (.6 + .35 * i) * sin(tau * t - tre * i), 0)

    def tai_dong(self, p, t, bien=.12, vay=None):
        """Tai cử động nhẹ; vay: thời điểm phẩy tai xua ruồi."""
        for s, n in HAI_BEN:
            v = 0 if vay is None else max(0, 1 - abs(t - vay) / .07) * sin(70 * t)
            p.xoay(f"tai_{n}", .3 * v, s * bien * sin(tau * t + s), s * .4 * v)

    def dien(self, ten, ham, khung, buoc=1):
        self._dt = getattr(self, "_dt", []) + [(ten, ham, khung, buoc)]

    def xong(self, doi_chat={}, giu_o=None, xa=None):
        khai(self.bo_, self.ma, self.cho_)
        self.nhap(self.k, doi_chat={"cao-su": "nhua", "dong": "nhua", "men": "nhua"} | doi_chat, o=giu_o or {})
        self.xuong = {b: (_bl(a), _bl(c), cha) for b, (a, c, cha, _) in self.X.items()}
        self.dung_xuong()
        ds = self._dt
        for d in ds:
            self.ghi(*d)
        self.luu()
        import nhe_xuong
        if xa:
            nhe_xuong.HAN_RIENG[self.ma] = xa
        nhe_xuong.lam(f"{self.cho_}/{self.ma}")
        f = kho.MO_HINH / f"{self.cho_}/{self.ma}.glb"
        J = json.loads(kho.doc_dau(f))
        tg = sum(J["accessors"][q["indices"]]["count"] // 3 for m in J["meshes"] for q in m["primitives"])
        print(f"### {self.cho_}/{self.ma}: {tg} tam giác, {len(J['materials'])} vật liệu, {len(self.X)} xương, {f.stat().st_size // 1024} KB, động tác: {', '.join(d[0] for d in ds)}", flush=True)


def ong_chan(P, canh=12):
    """Chân dựng liền thân, hai bên: P = [(x, y, z, rong, truoc, sau)...] từ trên xuống."""
    return doi(loft(P, canh, 3))


def chay(bang):
    """Gọi ở cuối script: python <script>.py [tên ...]"""
    chon = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:] if Path(sys.argv[0]).suffix == ".py" else []
    for ten in chon or bang:
        bang[ten]()
