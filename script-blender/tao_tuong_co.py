"""Tạo TƯỚNG CỜ: 5 tướng chibi gốc cho game cờ bàn, mỗi tướng có bộ xương và 4 động tác.

Cách chạy: kéo file này thả vào  chay-script.bat.
Muốn dựng riêng vài tướng thì điền tên vào CHON bên dưới, ví dụ  CHON = ["bong-chanh"].
Chú ý: script ghi đè các file cùng tên trong  file-blender/tuong-co/  và  mo-hinh/tuong-co/.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy
import bmesh  # phải nạp sau bpy
from bo_dung_hinh import GOC, HAI_BEN, Bau, Dang, Euler, Matrix, NhanVat, Que, Vector, cong, cos, ma_mau, muot, np, pi, sin, tau

CHON = []       # để trống là dựng tất cả
CO_DE = True    # đế lục giác dưới chân; đổi thành False nếu game đã có ô cờ riêng

# ===== BẢNG MÀU: đổi ở đây để ra bộ đồ khác =====
MAU_DONG_CO = {"da": "#c98555", "dong": "#c98a35", "dong2": "#8a5522", "sang": "#f4cf70", "ngoc": "#1f8a80", "ngoc2": "#0f5752",
               "vai": "#b8322c", "rau": "#33211d", "giay": "#5a3524", "mat": "#e08a2a", "phep": "#ffb52e"}
MAU_DANG_VY = {"da": "#f7cdb0", "den1": "#ff8f3a", "den2": "#ee5a35", "vien": "#f7c84e", "ao": "#3d2a78", "ao2": "#2a1c58",
               "toc": "#2c2352", "toc2": "#5a3fa0", "sao": "#e8323c", "gay": "#5d3428", "mat": "#e8743a", "phep": "#ffc04a"}
MAU_BONG_CHANH = {"da": "#dfa274", "long": "#1c7fd0", "long2": "#0f4f9e", "ngoc": "#35c5dc", "cam": "#f08a2c", "trang": "#fbf5e6",
                  "mo": "#2b2530", "quan": "#38435c", "giay": "#8a4f2a", "go": "#8b5a30", "thep": "#cfd8e0", "toc": "#5b3322", "mat": "#2f9e6a", "phep": "#6fe3ff"}
MAU_DA_NGA = {"da": "#e9c6c2", "toi": "#33274a", "toi2": "#231a35", "canh": "#a9dba0", "canh2": "#dff2c0", "dom": "#8a3f7c", "long": "#f3ead6",
              "toc": "#6b4a94", "toc2": "#c8e8a8", "thep": "#dfe8dc", "mat": "#9ad84a", "phep": "#c9ff8a"}
MAU_ONG_TRA = {"da": "#7fae5c", "bung": "#efe2b4", "mai": "#8c4a34", "mai2": "#64301f", "vien": "#d9a05a", "khan": "#4a3358", "may": "#f7f3ea",
               "la": "#4f9a3c", "la2": "#a6d65a", "am": "#b9583a", "am2": "#7c3322", "men": "#e9f2ea", "tra": "#c6d94a", "mat": "#7a5a2a", "phep": "#b8f07a"}
MAU_CHUNG = {"den": "#1b1220", "sang": "#ffffff", "ma": "#ff8a7c", "mieng": "#7d2f38", "da_de": "#6d7486", "da_de2": "#4a5064"}

HANG, GOI, CO_CHAN = (.075, 0, .275), (.084, -.018, .175), (.088, .005, .070)
VAI, KHUYU, TAY = (.130, 0, .475), (.205, .008, .385), (.275, -.015, .300)
TRUC = Matrix.Translation
P0 = np.array


def ben(s, d, rong=0):
    return (s * (d[0] + rong), d[1], d[2])


def xoay(x=0, y=0, z=0):
    return Euler((x, y, z)).to_matrix().to_4x4()


# ===================================================================
#                     PHẦN CHUNG CỦA MỌI TƯỚNG
# ===================================================================
class Tuong(NhanVat):
    """Dáng chibi cao khoảng hai đầu, đứng trên đế lục giác."""

    def __init__(self, ten, file, M, ti_le=1.0, rong_tay=0, rong_chan=0):
        super().__init__(ten, f"tuong-co/{file}", ti_le)
        self.M, self.rong_tay, self.rong_chan = M, rong_tay, rong_chan
        self.vl["kim"] = self._vat_lieu("Kim loai", .34)
        self._nut("kim").inputs["Metallic"].default_value = .55
        self.vl["phep"] = self._vat_lieu("Phep", .5)
        n = self._nut("phep").inputs
        n["Emission Color"].default_value = (*ma_mau(M["phep"]), 1)
        n["Emission Strength"].default_value = .55
        self.tay_theo = "nguc"   # đích của bàn tay tính theo xương này
        self.kep = None          # (xương vũ khí, điểm): tay trái đỡ vào vũ khí
        self.truc_hu = {}        # {hiệu ứng: trục xoay}, không ghi là trục z
        self.vu_khi = {}         # {"T" hoặc "P": tên xương vũ khí}
        t, c = rong_tay, rong_chan
        x = self.xuong = {
            "goc": ((0, 0, 0), (0, 0, .12), None),
            "hong": ((0, 0, .27), (0, 0, .36), "goc"),
            "nguc": ((0, 0, .36), (0, 0, .52), "hong"),
            "dau": ((0, 0, .55), (0, 0, 1.0), "nguc"),
        }
        for s, n in HAI_BEN:
            x[f"bap_tay_{n}"] = (ben(s, VAI, t), ben(s, KHUYU, t), "nguc")
            x[f"cang_tay_{n}"] = (ben(s, KHUYU, t), ben(s, TAY, t), f"bap_tay_{n}")
            x[f"dui_{n}"] = (ben(s, HANG, c), ben(s, GOI, c), "hong")
            x[f"cang_chan_{n}"] = (ben(s, GOI, c), ben(s, CO_CHAN, c), f"dui_{n}")
            x[f"ban_chan_{n}"] = (ben(s, CO_CHAN, c), (s * (.09 + c), -.12, .03), f"cang_chan_{n}")
            x[f"mat_{n}"] = ((s * .105, -.23, .775), (s * .105, -.23, .86), "dau")
        if CO_DE:
            self._de()

    def _nut(self, vl):
        return next(x for x in self.vl[vl].node_tree.nodes if x.type == "BSDF_PRINCIPLED")

    def _de(self):
        """Đế lục giác bằng đá, viền theo màu của tướng."""
        self.xuong["de"] = ((0, 0, -.09), (0, 0, 0), None)
        R, m = .43, MAU_CHUNG
        for diem, r, mau, vl in (
            ([-.090, -.082, -.030, -.022], [R - .012, R, R, R - .012], m["da_de2"], "vai"),
            ([-.024, -.020, -.010, -.007], [R - .030, R - .022, R - .022, R - .034], self.M["phep"], "phep"),
            ([-.012, -.007, -.002, 0], [R - .050, R - .044, R - .044, R - .054], m["da_de"], "vai"),
        ):
            self.ong([(0, 0, z) for z in diem], r, "de", mau, vl, canh=6, ngang=(1, 0, 0))

    # ----- Hình cơ bản -----
    def phien(self, pts, day, xuong, mau, vl="vai", doi=Matrix(), mep=.25, tam=None):
        """Tấm phồng ở giữa, mỏng ở mép: lông vũ, cánh, ngôi sao. pts là đường viền trong mặt phẳng XZ.

        mau: một mã màu, hoặc (màu giữa, màu viền).
        """
        pts = [P0(p, float) for p in pts]
        n = len(pts)
        tam = np.mean(pts, 0) if tam is None else tam
        v = [(p[0], -day * mep, p[1]) for p in pts] + [(p[0], day * mep, p[1]) for p in pts]
        v += [(tam[0], -day, tam[1]), (tam[0], day, tam[1])]
        f = []
        for i in range(n):
            j = (i + 1) % n
            f += [(2 * n, i, j), (2 * n + 1, n + j, n + i), (i, n + i, n + j, j)]
        me = bpy.data.meshes.new("phien")
        me.from_pydata([tuple(map(float, x)) for x in v], [], f)
        me.transform(doi)
        bm = bmesh.new()
        bm.from_mesh(me)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me)
        bm.free()
        o = bpy.data.objects.new("phien", me)
        self.canh.collection.objects.link(o)
        a, b = mau if isinstance(mau, tuple) else (mau, mau)
        return self._gan(o, xuong, np.stack([ma_mau(b)] * (2 * n) + [ma_mau(a)] * 2), vl)

    def vong(self, tam, r, day, xuong, mau, vl="vai", doi=Matrix(), n=33, canh=8, truc="z"):
        """Vòng tròn quanh trục z hoặc y."""
        d = [(tam[0] + r * cos(a), tam[1] + (r * sin(a) if truc == "z" else 0), tam[2] + (0 if truc == "z" else r * sin(a)))
             for a in np.linspace(0, tau, n)]
        return self.ong(d, day, xuong, mau, vl, canh, ngang=(0, 0, 1) if truc == "z" else (0, 1, 0), doi=doi)

    # ----- Thân người -----
    def mat_mui(self, d, may=.009, cuoi=.045, nghieng=0, mi=True, z=.775, x=.105, mieng=.672, nua=0, ma=True):
        """Mắt to có tròng màu, lông mày, má hồng, miệng. nghieng > 0 là mày xếch dữ. nua: mí sụp."""
        m = MAU_CHUNG
        for s, n in HAI_BEN:
            b = f"mat_{n}"
            self.xuong[b] = ((s * x, -.23, z), (s * x, -.23, z + .085), "dau")
            self.dan(d, (s * x, -1, z), (.047, .063, .012), b, m["den"])
            self.dan(d, (s * x, -1, z - .010), (.036, .046, .0175), b, self.M["mat"])
            self.dan(d, (s * x, -1, z - .002), (.017, .026, .0215), b, m["den"], chi_tiet=2)
            self.dan(d, (s * x + .015, -1, z + .025), (.0155, .0185, .0225), b, m["sang"], chi_tiet=2)
            self.dan(d, (s * x - .015, -1, z - .030), (.0075, .0085, .0215), b, m["sang"], chi_tiet=2)
            if mi:
                self.net(d, [(s * (x + a), -1, z + h) for a, h in ((-.044, .036), (-.022, .060), (.010, .066), (.038, .050), (.060, .034))],
                         [.004, .008, .010, .009, .002], b, m["den"], noi=.010)
            if ma:
                self.dan(d, (s * (x + .062), -1, z - .078), (.034, .020, .005), "dau", m["ma"], vl="da")
            if may:
                self.net(d, [(s * a, -1, z + h) for a, h in ((x - .046, .098 - nghieng), (x, .104), (x + .046, .090 + nghieng * .6))],
                         [may * .8, may, may * .4], "dau", self.M.get("may", self.M.get("toc", self.M.get("rau"))), noi=.003)
        if mieng:
            u = np.linspace(-1, 1, 9)
            self.net(d, [(cuoi * a, -1, mieng + .016 * a * a) for a in u], [.003] + [.0068] * 7 + [.003], "dau", m["mieng"], noi=.001)

    def dau_nguoi(self, tai=True, mui=True, **mat):
        da = self.M["da"]
        ds = [Bau((0, 0, .820), (.275, .255, .255), "dau", da), Bau((0, -.035, .735), (.235, .205, .155), "dau", da)]
        if tai:
            ds += [Bau((s * .272, .012, .765), (.034, .046, .056), "dau", da) for s in (1, -1)]
        if mui:
            ds.append(Bau((0, -.250, .722), (.022, .024, .018), "dau", da))
        d = self.hoa(ds, .015, 5, .34)
        self.ong([(0, 0, .48), (0, 0, .55), (0, 0, .62)], [.062, .058, .064], [(0, "nguc"), (.4, "nguc"), (.8, "dau")], da, "da")
        self.mat_mui(d, **mat)
        return d

    def than(self, vong, mau, canh=24):
        """Thân áo từ các vòng (z, rộng, dày), dưới lên trên."""
        z0, z1 = vong[0][0], vong[-1][0]
        moc = [((z - z0) / (z1 - z0), b) for z, b in ((z0, "hong"), (max(z0 + .001, .31), "hong"), (.42, "nguc"), (z1, "nguc"))]
        return self.ong([(0, 0, z) for z, _, _ in vong], [(a, b) for _, a, b in vong], moc, mau, canh=canh, ngang=(1, 0, 0))

    def tay(self, mau_ao, dai=1.0, r0=.056, r1=.056, da=None, mau_tay=None):
        """Cánh tay, ống tay áo dài tới `dai` (0 đến 1), bàn tay nắm kiểu chibi."""
        da, mau_tay = da or self.M["da"], mau_tay or da or self.M["da"]
        for s, n in HAI_BEN:
            a, b, c = (P0(ben(s, x, self.rong_tay)) for x in (VAI, KHUYU, TAY))
            bap, cang = f"bap_tay_{n}", f"cang_tay_{n}"
            d = cong([a, (a + b) / 2, b, (b + c) / 2, c], 13)
            self.ong(d, .039, [(0, bap), (.40, bap), (.62, cang)], da, "da", 10)
            k = max(3, int(round(12 * dai)) + 1)
            L = 12 / (k - 1)
            self.cau(a, (.058, .058, .058), bap, mau_ao, "vai", chi_tiet=2)
            self.ong(d[:k], list(np.linspace(r0, r1, k)), [(0, bap), (min(1, .40 * L), bap)] + ([(.62 * L, cang)] if .62 * L < 1 else []),
                     mau_ao, canh=14, mep=.010)
            doc = (c - b) / np.linalg.norm(c - b)
            truoc = P0((0, -1.0, 0))
            trong = np.cross(doc, truoc) * s
            trong = -trong if trong[0] * s > 0 else trong
            ds = [Bau(c, (.050, .052, .050), cang, mau_tay), Que(c - doc * .05, c, .034, .042, cang, mau_tay)]
            for i in range(3):   # ba ngón mập nắm lại
                g = c + doc * .034 + truoc * (.030 - .030 * i)
                ds.append(Que(g, g + trong * .030, .0185, .0170, cang, mau_tay))
            ds.append(Que(c + truoc * .040, c + truoc * .052 + trong * .030 + doc * .012, .019, .016, cang, mau_tay))
            self.hoa(ds, .0085, 2, .34)

    def chan(self, mau_quan, mau_giay, de_giay, r=.066, vien=None):
        for s, n in HAI_BEN:
            h, g, c = (P0(ben(s, x, self.rong_chan)) for x in (HANG, GOI, CO_CHAN))
            dui, cang, ban = f"dui_{n}", f"cang_chan_{n}", f"ban_chan_{n}"
            self.ong(cong([h, g, c], 11), list(np.linspace(r + .006, r - .006, 11)), [(0, "hong"), (.15, dui), (.38, dui), (.62, cang)], mau_quan, canh=14)
            x = c[0]
            self.hoa([Que((x, .008, .118), (x, .002, .060), .058, .056, ban, mau_giay), Bau((x + s * .004, -.052, .052), (.063, .094, .046), ban, mau_giay)],
                     .0115, 3, .34, vl="vai")
            self.ong([(x + s * .003, -.040, z) for z in (0, .005, .018, .022)], [(.058, .100), (.064, .106), (.064, .106), (.058, .100)], ban, de_giay, canh=18, ngang=(1, 0, 0))
            self.vong((x, .008, .128), .056, .013, ban, vien or de_giay, n=19, canh=6)

    def ngon(self, o, a, b, tu=.35, canh=8):
        """Tô lại một lọn tóc dựng bằng ong(): màu a, chỉ chuyển sang b ở phần ngọn."""
        me = o.data
        chi = np.empty(len(me.loops), int)
        me.loops.foreach_get("vertex_index", chi)
        vong = chi // canh
        t = np.clip((vong / vong.max() - tu) / (1 - tu), 0, 1)[:, None]
        t = t * t * (3 - 2 * t)
        c = ma_mau(a) * (1 - t) + ma_mau(b) * t
        me.color_attributes["Mau"].data.foreach_set("color", np.concatenate([c, np.ones((len(c), 1))], 1).astype("f4").ravel())

    def toc_sau(self, mau, so=7, day=.60, r=.300, rong=.062):
        """Các lọn tóc phủ sau gáy, so le nhau."""
        for i, g in enumerate(np.linspace(-1.25, 1.25, so)):
            k = day + .030 * (i % 2)
            d = cong([(.06 * sin(g), .06 + .05 * cos(g), 1.100), (r * .80 * sin(g), .045 + r * .74 * cos(g), 1.005), (r * 1.02 * sin(g), .045 + r * .93 * cos(g), .840),
                      (r * .95 * sin(g), .045 + r * .84 * cos(g), .700), (r * .92 * sin(g), .050 + r * .82 * cos(g), k)], 11)
            o = self.ong(d, [(rong * u, rong * u * .36) for u in (.4, .75, .95, 1.05, 1.1, 1.1, 1.05, .95, .75, .45, .05)], "dau", mau[0], canh=8, ngang=(cos(g), -sin(g), 0))
            self.ngon(o, *mau, .45)

    def hieu_ung(self, ten, ve):
        """Hiệu ứng phép: lúc thường thu nhỏ, giấu trong đế; động tác phóng nó ra. ve(xương, ma trận)."""
        self.xuong[ten] = ((0, 0, -.05), (0, 0, -.03), "goc")
        ve(ten, TRUC((0, 0, -.05)) @ Matrix.Scale(.02, 4))

    # ----- Tư thế -----
    def the(self, p, k):
        """Đặt tư thế từ bảng khoá k (xem MAC_DINH)."""
        p.xoay("goc", z=k["quay"][0])
        p.doi("goc", *k["bay"])
        p.doi("hong", *k["ha"])
        for b in ("hong", "nguc", "dau"):
            p.xoay(b, *k[b])
        g = p.bien("goc")
        g_xoay = g.to_3x3()
        for s, n in HAI_BEN:
            c = Vector(ben(s, CO_CHAN, self.rong_chan)) + Vector(k[f"c{n}"][:3])
            p.voi(f"dui_{n}", f"cang_chan_{n}", g @ c, g_xoay @ Vector((s * .15, -1, 0)))
            nga = k[f"c{n}"][3]
            cha = p.bien(f"cang_chan_{n}").to_quaternion().to_matrix()
            p.q[f"ban_chan_{n}"] = cha.inverted() @ g_xoay @ Euler((nga, 0, 0)).to_matrix()
            p.gian(f"mat_{n}", 1, k["mat"][0])
        khung = p.bien(self.tay_theo)
        for s, n in reversed(HAI_BEN):   # tay phải trước, vì tay trái có thể đỡ vũ khí ở tay phải
            dich = p.bien(self.kep[0]) @ Vector(self.kep[1]) if n == "T" and self.kep else khung @ Vector(k[n])
            p.voi(f"bap_tay_{n}", f"cang_tay_{n}", dich, g_xoay @ Vector((s, .35, -.55)))
            vk = self.vu_khi.get(n)
            if vk:
                cha = p.bien(f"cang_tay_{n}").to_quaternion().to_matrix()
                p.q[vk] = cha.inverted() @ g_xoay @ Euler(k[f"v{n}"]).to_matrix()
        for ten, v in k.items():
            if ten.startswith("hu_"):
                x, y, z, co, rz = v
                p.doi(ten, x, y, z + .05)
                p.gian(ten, max(.01, co * 50), max(.01, co * 50))
                p.xoay(ten, **{self.truc_hu.get(ten, "z"): rz})

    def hoan_thien(self, dung, danh, chieu, phu, them_chieu=None, khung=(30, 48)):
        """dung: tư thế đứng. danh, chieu: danh sách mốc [(thời điểm, khoá thay đổi), ...]. phu(p, t, manh): tóc, áo, cánh đung đưa.

        them_chieu(p, t): chỉnh thêm riêng cho động tác tung chiêu.
        """
        self.dung_xuong()
        goc = {**MAC_DINH, **{f"hu_{t}"[3:] if t.startswith("hu_") else t: (0, 0, 0, 0, 0) for t in self.xuong if t.startswith("hu_")}, **dung}

        def mem(moc):
            """Điền đủ khoá cho từng mốc; bắt đầu và kết thúc ở tư thế đứng."""
            ra = [(0, goc)]
            for t, k in moc:
                ra.append((t, {**ra[-1][1], **k}))
            return ra + [(1, {**goc, "quay": ra[-1][1]["quay"]})]   # xoay trọn vòng thì không quay ngược lại

        def chay(moc, them=None):
            moc = mem(moc)

            def ham(p, t):
                i = max(j for j, (x, _) in enumerate(moc[:-1]) if x <= t + 1e-9)
                (t0, a), (t1, b) = moc[i], moc[i + 1]
                u = muot(t0, t1, t)
                self.the(p, {ten: P0(a[ten], float) * (1 - u) + P0(b[ten], float) * u for ten in goc})
                phu(p, t, 1.6)
                if them:
                    them(p, t)
            return ham

        def dung_tho(p, t):
            h, h2 = sin(tau * t), sin(tau * t - .8)
            k = {ten: P0(v, float) for ten, v in goc.items()}
            k["ha"] = k["ha"] + (0, 0, -.004 + .004 * h)
            k["dau"] = k["dau"] + (.025 * h2, .025 * h, .03 * h)
            k["T"], k["P"] = k["T"] + (0, 0, .008 * h2), k["P"] + (0, 0, .008 * h2)
            k["mat"] = k["mat"] * (1 - .92 * max(0, 1 - abs(t - .62) / .035))
            self.the(p, k)
            p.gian("nguc", 1 + .016 * h, 1 + .014 * h)
            phu(p, t, 1)

        def di(p, t):
            k = {ten: P0(v, float) for ten, v in goc.items()}
            lac = cos(tau * t)
            k["ha"] = k["ha"] + (0, 0, -.018 + .016 * cos(2 * tau * t + .6))
            k["hong"] = k["hong"] + (.07, .06 * sin(tau * t), .12 * lac)
            k["nguc"] = k["nguc"] + (.02, -.05 * sin(tau * t), -.20 * lac)
            k["dau"] = k["dau"] + (-.06 + .03 * sin(2 * tau * t), .04 * sin(tau * t), .08 * lac)
            for (s, n), le in zip(HAI_BEN, (0, .5)):
                f, sai = (t + le) % 1, .068
                if f < .5:
                    y, z, g = -sai + 4 * sai * f, 0, -.28 * (1 - muot(0, .10, f)) + .40 * muot(.36, .5, f)
                else:
                    u = (f - .5) * 2
                    y, z, g = sai - 2 * sai * muot(0, 1, u), .055 * sin(pi * u), .40 * (1 - muot(0, .45, u)) - .28 * muot(.55, 1, u)
                k[f"c{n}"] = P0((0, y, z + .05 * max(0, g), g))
                k[n] = k[n] + (0, .045 * cos(tau * (t + le)), .008 * sin(2 * tau * t))
            self.the(p, k)
            phu(p, t, 1.5)

        self.ghi("Dung tho", dung_tho, 72, 2)
        self.ghi("Di chuyen", di, 24)
        self.ghi("Danh thuong", chay(danh), khung[0])
        self.ghi("Tung chieu", chay(chieu, them_chieu), khung[1])
        self.luu()


# T, P: vị trí bàn tay. vT, vP: hướng vũ khí. cT, cP: bàn chân (dịch x, y, z, ngửa mũi).
# ha: hạ người, chân vẫn bám đất. bay: nhấc cả người. quay: xoay cả người. mat: độ mở mắt.
MAC_DINH = {"quay": (0,), "bay": (0, 0, 0), "ha": (0, 0, 0), "hong": (0, 0, 0), "nguc": (0, 0, 0), "dau": (0, 0, 0), "mat": (1,),
            "T": (.25, -.05, .30), "P": (-.25, -.05, .30), "vT": (0, 0, 0), "vP": (0, 0, 0), "cT": (0, 0, 0, 0), "cP": (0, 0, 0, 0)}


def sao(canh, R, r, goc=0):
    """Đường viền ngôi sao nhiều cánh."""
    return [((R if i % 2 == 0 else r) * sin(goc + pi * i / canh), (R if i % 2 == 0 else r) * cos(goc + pi * i / canh)) for i in range(2 * canh)]


def la(dai, rong, n=7, phinh=.45):
    """Đường viền chiếc lá hoặc lông vũ, gốc ở (0, 0), ngọn ở (0, dai)."""
    u = np.linspace(0, 1, n + 1)[1:-1]
    w = rong * np.sin(pi * u ** (np.log(.5) / np.log(phinh))) ** .8
    phai = [(a, dai * t) for a, t in zip(w, u)]
    return [(0, 0)] + phai + [(0, dai)] + [(-a, z) for a, z in phai[::-1]]


def khep(pts, n=36):
    """Làm mềm một đường viền khép kín."""
    return [p[:2] for p in cong([(*p, 0) for p in pts + pts[:1]], n + 1)[:-1]]


# ===================================================================
#            ĐỒNG CỔ: đỡ đòn, lực sĩ mang khiên trống đồng
# ===================================================================
def dong_co():
    M = MAU_DONG_CO
    nv = Tuong("Dong Co", "dong-co", M, 1.10, .045, .022)
    nv.vl["da"] = nv.vl["vai"]   # có thêm kim loại nên gộp bớt, giữ tối đa 4 vật liệu
    d = nv.dau_nguoi(may=.017, nghieng=.034, mi=False, mieng=None, z=.768)
    nv.hoa([Bau((0, .062, .765), (.284, .222, .195), "dau", M["rau"])], .016, 3, .30, vl="vai")
    # Râu quai nón tết hai bím, ria vểnh
    nv.hoa([Bau((0, -.120, .655), (.200, .135, .105), "dau", M["rau"]), Bau((0, -.165, .600), (.120, .085, .080), "dau", M["rau"])]
           + [Bau((s * .205, -.050, .735), (.050, .085, .095), "dau", M["rau"]) for s in (1, -1)], .013, 3, .30, vl="vai")
    for s in (1, -1):
        nv.ong(cong([(s * .008, -.262, .690), (s * .060, -.272, .682), (s * .118, -.245, .690), (s * .160, -.215, .726)], 9),
               [.020, .025, .027, .026, .024, .020, .015, .010, .003], "dau", M["rau"], canh=8)
        nv.ong(cong([(s * .050, -.210, .580), (s * .060, -.225, .530), (s * .056, -.215, .475)], 7), [.032, .034, .030, .027, .025, .022, .006], "dau", M["rau"], canh=8)
        nv.vong((s * .058, -.221, .510), .028, .010, "dau", M["dong"], "kim", n=15, canh=6)
    # Mũ đồng chỏm tròn, viền dày, mào lông chim xoè
    a = np.linspace(0, pi / 2 * .96, 9)
    nv.ong([(0, .012, .880 + .232 * sin(x)) for x in a], [(.296 * cos(x), .280 * cos(x)) for x in a], "dau",
           lambda i, j: M["dong2"] if i in (3,) else M["dong"], "kim", canh=30, ngang=(1, 0, 0))
    vien = [(.298 * cos(g), .012 + .282 * sin(g), .886) for g in np.linspace(0, tau, 41)]
    nv.ong(vien, (((.026, .020),) * 41), "dau", M["sang"], "kim", canh=8, ngang=(0, 0, 1))
    for i in range(12):
        g = tau * (i + .5) / 12
        nv.cau((.314 * cos(g), .012 + .298 * sin(g), .886), (.012, .012, .012), "dau", M["dong2"], "kim", chi_tiet=1)
    for i, g in enumerate(np.linspace(-1.02, 1.02, 7)):
        dai = .33 - .05 * abs(g)
        doi = TRUC((.10 * sin(g), -.02 + .006 * (i % 2), 1.075 - .05 * abs(g))) @ xoay(.10, g, 0)
        nv.phien(la(dai, .050, 9, .62), .016, "mao", (M["ngoc"], M["ngoc2"]), doi=doi)
        nv.phien([(x, z + dai * .70) for x, z in la(.075, .024, 6, .5)], .021, "mao", M["sang"], doi=doi)
    nv.ong([(0, y, .985) for y in (-.235, -.275, -.284, -.288)], [.075, .072, .060, .004], "dau", lambda i, j: M["sang"] if i == 1 else M["dong"], "kim", canh=20, ngang=(1, 0, 0))
    nv.phien(sao(8, .052, .024), .014, "dau", M["sang"], "kim", TRUC((0, -.286, .985)))
    # Thân: áo vải đỏ, giáp ngực đồng, đai lưng, khố trước
    nv.than([(.235, .165, .140), (.245, .182, .155), (.300, .196, .172), (.370, .200, .174), (.440, .185, .154), (.500, .140, .112), (.545, .075, .072)], M["vai"])
    nv.ong([(0, 0, z) for z in (.345, .352, .400, .450, .490, .515)], [(.200, .176), (.212, .188), (.212, .188), (.200, .170), (.170, .140), (.135, .112)], "nguc",
               lambda i, j: M["sang"] if i == 0 else M["dong"], "kim", canh=28, ngang=(1, 0, 0))
    nv.ong([(0, 0, z) for z in (.285, .292, .328, .336)], [(.198, .172), (.212, .186), (.212, .186), (.198, .172)], "hong", M["giay"], canh=28, ngang=(1, 0, 0))
    nv.ong([(0, y, .310) for y in (-.170, -.205, -.212)], [.052, .050, .004], "hong", M["sang"], "kim", canh=18, ngang=(1, 0, 0))
    nv.phien(sao(6, .034, .016), .010, "hong", M["dong2"], "kim", TRUC((0, -.213, .310)))
    for y, r in ((-.190, -.05), (.185, .05)):
        nv.ong([(0, y, .295), (0, y * 1.08, .220), (0, y * 1.10, .135), (0, y * 1.10, .110)], [(.075, .010), (.085, .010), (.088, .010), (.088, .010)], "hong",
               lambda i, j: M["sang"] if i == 2 else M["ngoc"], canh=12, ngang=(1, 0, 0))
    nv.tay(M["vai"], .42, .064, .066)
    for s, n in HAI_BEN:   # giáp vai, vòng tay
        for k, (r, z) in enumerate(((.098, .500), (.078, .535))):
            x = s * (.178 - .012 * k)
            nv.ong([(x + s * .5 * r * sin(u) * .5, 0, z - .035 + r * .75 * sin(u)) for u in np.linspace(0, 1.5, 6)], [r * cos(u) for u in np.linspace(0, 1.5, 6)],
                   f"bap_tay_{n}", lambda i, j: M["sang"] if i == 0 else M["dong"], "kim", canh=18, ngang=(1, 0, 0))
        b, c = (P0(ben(s, x, .045)) for x in (KHUYU, TAY))
        nv.ong([b + (c - b) * u for u in (.22, .26, .66, .70)], [.046, .054, .050, .042], f"cang_tay_{n}", M["dong"], "kim", canh=14)
    nv.chan("#4a2f3a", M["giay"], "#2f1d18", .072, M["dong"])
    # Khiên trống đồng (tay trái): mặt trống quay ra trước, có ngôi sao và vành hoa văn
    T = P0(ben(1, TAY, .045))
    y0 = [(.030, .120), (.020, .165), (-.005, .150), (-.030, .160), (-.045, .212), (-.060, .226), (-.076, .226), (-.082, .214),
          (-.0835, .192), (-.0850, .172), (-.0865, .146), (-.0880, .126), (-.0895, .100), (-.0910, .004)]
    vach = [M["dong2"], M["dong"], M["dong2"], M["dong"], M["dong"], M["sang"], M["sang"], M["dong2"], M["dong"], M["ngoc2"], M["dong"], M["dong2"], M["dong"]]
    nv.ong([T + (0, y, 0) for y, _ in y0], [r for _, r in y0], "khien", lambda i, j: vach[i], "kim", canh=40, ngang=(1, 0, 0))
    nv.phien(sao(12, .100, .038), .016, "khien", M["sang"], "kim", TRUC(T + (0, -.090, 0)))
    for i in range(16):
        g = tau * i / 16
        nv.cau(T + (.159 * cos(g), -.087, .159 * sin(g)), (.0095, .008, .0095), "khien", M["sang"], "kim", chi_tiet=1)
    # Dùi trống (tay phải)
    P = P0(ben(-1, TAY, .045))
    nv.ong([P + (0, 0, z) for z in (-.150, -.10, .10, .250)], [.018, .017, .018, .020], "dui_trong", M["giay"], canh=10)
    nv.cau(P + (0, 0, -.155), (.026, .026, .022), "dui_trong", M["dong"], "kim", chi_tiet=2)
    nv.ong([P + (0, 0, z) for z in (.205, .215, .245, .300, .355, .385, .395)], [.060, .090, .112, .118, .112, .090, .050], "dui_trong",
           lambda i, j: M["dong"] if i in (0, 5) else M["vai"], canh=20)
    nv.vong(P + (0, 0, .300), .118, .012, "dui_trong", M["sang"], "kim", n=25, canh=6)
    nv.xuong.update({"mao": ((0, 0, 1.06), (0, 0, 1.30), "dau"), "khien": (tuple(T), tuple(T + (0, 0, .15)), "cang_tay_T"),
                     "dui_trong": (tuple(P), tuple(P + (0, 0, .2)), "cang_tay_P")})
    nv.vu_khi = {"T": "khien", "P": "dui_trong"}

    def song(b, m):
        for r, w in ((1, .055), (.72, .035)):
            nv.vong((0, 0, 0), r, ((w, .035),) * 41, b, M["phep"], "phep", m, n=41, canh=6)
    nv.hieu_ung("hu_song", song)

    dung = {"T": (.200, -.200, .355), "P": (-.300, -.090, .290), "vP": (.25, -.22, 0), "vT": (0, 0, .10), "nguc": (.02, 0, 0), "cT": (.02, -.02, 0, 0), "cP": (-.02, .02, 0, 0)}
    danh = [(.32, {"P": (-.270, .060, .560), "vP": (-.70, -.35, 0), "nguc": (-.08, 0, -.40), "dau": (0, 0, .25), "ha": (0, .02, -.02)}),
            (.50, {"P": (-.090, -.270, .400), "vP": (1.45, .15, 0), "nguc": (.20, 0, .40), "dau": (0, 0, -.25), "ha": (0, -.04, -.035), "T": (.26, -.10, .37)}),
            (.66, {})]
    chieu = [(.25, {"P": (-.230, .040, .620), "vP": (-.60, -.50, 0), "T": (.21, -.17, .56), "vT": (-.25, 0, 0), "nguc": (-.14, 0, -.15), "dau": (-.10, 0, 0), "ha": (0, 0, .004)}),
             (.42, {"bay": (0, -.02, .16), "cT": (.02, .03, .02, .4), "cP": (-.02, .05, .02, .4)}),
             (.52, {"bay": (0, 0, 0), "ha": (0, 0, -.060), "cT": (.05, -.03, 0, 0), "cP": (-.05, .03, 0, 0), "T": (.140, -.230, .330), "vT": (.12, 0, 0),
                    "P": (-.170, -.240, .420), "vP": (.75, 1.0, 0), "nguc": (.24, 0, .10), "dau": (-.05, 0, 0), "mat": (.55,), "hu_song": (0, 0, .03, .10, 0)}),
             (.72, {"hu_song": (0, 0, .03, .95, .6), "mat": (1,)}), (.80, {"hu_song": (0, 0, -.05, 0, .6), "nguc": (.12, 0, .05)})]

    def phu(p, t, m):
        p.xoay("mao", .07 * m * sin(tau * t - 1), .03 * m * sin(tau * t))
    nv.hoan_thien(dung, danh, chieu, phu)


# ===================================================================
#               ĐĂNG VY: pháp sư, váy đèn lồng, gậy đèn ông sao
# ===================================================================
def dang_vy():
    M = MAU_DANG_VY
    nv = Tuong("Dang Vy", "dang-vy", M, 1.0)
    d = nv.dau_nguoi(may=.007, cuoi=.036)
    nv.dan(d, (0, -1, .668), (.017, .009, .006), "dau", "#e0485a", vl="da", chi_tiet=2)
    # Tóc: chỏm, mái bằng, hai lọn trước tai, hai búi vòng
    nv.hoa([Bau((0, .045, .845), (.296, .268, .262), "dau", M["toc"]), Bau((0, .130, .700), (.245, .150, .150), "dau", M["toc"])], .016, 4, .30, vl="vai")
    nv.toc_sau((M["toc"], M["toc2"]), 7, .590)
    for i, x in enumerate(np.linspace(-.205, .205, 8)):
        y = -.262 * np.sqrt(1 - (x / .30) ** 2)
        nv.ong(cong([(x * .55, y * .62, 1.055), (x * .92, y * .98, .985), (x * 1.12, y * 1.05, .880 - .012 * (i % 2))], 8),
               [(w, w * .42) for w in (.030, .044, .050, .052, .050, .043, .030, .006)], "dau", M["toc"], canh=8, ngang=(1, 0, 0))
    for s, n in HAI_BEN:
        nv.ong(cong([(s * .200, -.120, .960), (s * .268, -.125, .830), (s * .272, -.115, .690), (s * .240, -.125, .585)], 11),
               [(w, w * .62) for w in (.030, .042, .047, .048, .047, .045, .042, .037, .029, .018, .004)], "dau", (M["toc"], M["toc2"]), canh=10, ngang=(0, 1, 0))
        tam = P0((s * .215, .040, 1.105))
        nv.ong([tam + (s * .088 * cos(g) + s * .02 * sin(g), .0, .098 * sin(g)) for g in np.linspace(-1.2, tau - 1.2, 25)], .031, f"bui_{n}", (M["toc"], M["toc2"]), canh=10)
        nv.vong((s * .185, .035, 1.035), .040, .014, f"bui_{n}", M["vien"], "bong", n=17, canh=6)
        nv.xuong[f"bui_{n}"] = ((s * .17, .035, 1.01), (s * .24, .04, 1.17), "dau")
        # Bông tai đèn lồng nhỏ
        nv.ong([(s * .300, .0, z) for z in (.722, .712, .690, .665, .645, .637)], [.010, .024, .032, .032, .022, .010], "dau", lambda i, j: M["vien"] if i in (0, 4) else M["sao"], canh=10)
    # Váy đèn lồng: phồng tròn, nan dọc, đai vàng
    vong = [(.092, .120), (.088, .150), (.108, .172), (.150, .222), (.200, .243), (.250, .232), (.295, .185), (.330, .132)]
    nv.ong([(0, 0, z) for z, _ in vong], [r for _, r in vong], [(0, "hong"), (1, "hong")], lambda i, j: M["vien"] if i == 1 else M["den1"] if (j // 2) % 2 else M["den2"], canh=32, ngang=(1, 0, 0))
    for j in range(8):
        g = tau * (j + .5) / 8
        nv.ong([((r + .003) * cos(g), (r + .003) * sin(g), z) for z, r in vong[2:]], .0075, "hong", M["vien"], canh=5)
    nv.vong((0, 0, .100), .166, .014, "hong", M["vien"], "bong", n=41)
    nv.than([(.310, .118, .100), (.330, .132, .112), (.380, .126, .108), (.440, .140, .112), (.490, .118, .094), (.530, .072, .066)], M["ao"])
    nv.ong([(0, 0, z) for z in (.322, .328, .356, .362)], [(.124, .106), (.138, .120), (.138, .120), (.124, .106)], "hong", M["vien"], "bong", canh=26, ngang=(1, 0, 0))
    nv.ong(cong([(0, -.125, .345), (0, -.205, .300), (0, -.262, .215), (0, -.245, .130)], 9), [(.030, .008)] * 8 + [(.034, .008)], "hong", M["sao"], canh=8, ngang=(1, 0, 0))
    nv.phien(sao(5, .034, .015), .012, "hong", M["vien"], "bong", TRUC((0, -.132, .342)))
    for s in (1, -1):   # cổ áo chéo
        nv.ong(cong([(s * .062, -.050, .532), (s * .040, -.105, .480), (-s * .030, -.120, .415)], 7), .013, "nguc", M["den1"] if s > 0 else M["den2"], canh=6)
    nv.tay(M["ao"], .92, .054, .088)
    for s, n in HAI_BEN:
        b, c = (P0(ben(s, x)) for x in (KHUYU, TAY))
        nv.vong((0, 0, 0), .086, .011, f"cang_tay_{n}", M["vien"], "bong", TRUC(b + (c - b) * .84) @ Vector((0, 0, 1)).rotation_difference(Vector(c - b)).to_matrix().to_4x4(), n=21, canh=6)
    nv.chan("#f3e3cf", M["sao"], M["ao2"], .048, M["vien"])
    # Gậy đèn ông sao (tay phải)
    P = P0(ben(-1, TAY))
    nv.ong([P + (0, 0, z) for z in np.linspace(-.29, .50, 7)], [.015, .014, .014, .014, .014, .014, .015], "gay", M["gay"], canh=10)
    nv.cau(P + (0, 0, -.29), (.022, .022, .022), "gay", M["vien"], "bong", chi_tiet=2)
    S = P + (0, 0, .680)
    nv.phien(sao(5, .185, .082), .058, "gay", ("#ffd668", M["sao"]), "bong", TRUC(S), mep=.16)
    nv.vong(S, .190, .011, "gay", M["vien"], "bong", n=41, truc="y")
    for i in range(5):   # nan tre dọc cánh sao
        g = tau * i / 5
        for h in (-1, 1):
            nv.ong([S + (0, h * .058, 0), S + (.185 * sin(g), h * .010, .185 * cos(g))], .006, "gay", M["vien"], canh=5)
    nv.cau(S + (0, -.056, 0), (.030, .020, .030), "gay", "#fff0b0", "phep", chi_tiet=2)
    for s in (1, -1):   # tua lụa
        nv.ong(cong([S + (s * .112, 0, -.152), S + (s * .125, 0, -.215), S + (s * .118, 0, -.285)], 7), [.007, .008, .016, .018, .019, .021, .022], "tua", (M["vien"], M["sao"]), canh=8)
    # Ba đèn hoa đăng nhỏ bay vòng quanh
    nv.xuong["quy_dao"] = ((0, 0, .20), (0, 0, .30), "goc")
    for i in range(3):
        g = tau * i / 3 + .6
        c = P0((.400 * cos(g), .400 * sin(g), .200 + .045 * i))
        b = f"den_{i + 1}"
        nv.ong([c + (0, 0, z) for z in (-.050, -.044, -.024, 0, .024, .044, .050)], [.016, .030, .047, .052, .047, .030, .016], b,
               lambda i_, j: M["vien"] if i_ in (0, 5) else ("#ffd98a" if j % 2 else "#ffb04a"), "phep", canh=12)
        nv.xuong[b] = (tuple(c), tuple(c + (0, 0, .06)), "quy_dao")
    nv.xuong.update({"gay": (tuple(P), tuple(P + (0, 0, .25)), "cang_tay_P"), "tua": (tuple(S - (0, 0, .15)), tuple(S - (0, 0, .28)), "gay")})
    nv.vu_khi = {"P": "gay"}
    nv.hieu_ung("hu_sao", lambda b, m: (nv.phien(sao(5, 1, .44), .30, b, ("#fff3b8", M["phep"]), "phep", m, mep=.12), nv.vong((0, 0, 0), 1.08, .05, b, M["vien"], "phep", m, truc="y", canh=6)))

    nv.truc_hu = {"hu_sao": "y"}

    dung = {"P": (-.290, -.110, .345), "vP": (.10, -.19, 0), "T": (.235, -.120, .300), "dau": (0, .04, 0)}
    danh = [(.34, {"P": (-.260, .020, .470), "vP": (-.45, -.20, 0), "nguc": (-.06, 0, -.30), "dau": (0, 0, .20), "T": (.20, -.17, .40)}),
            (.52, {"P": (-.150, -.225, .420), "vP": (.95, .05, 0), "nguc": (.12, 0, .30), "dau": (0, 0, -.18), "ha": (0, -.03, -.015), "T": (.27, .02, .33), "hu_sao": (-.10, -.55, .80, .05, 0)}),
            (.72, {"hu_sao": (-.10, -1.15, .75, .11, 3), }), (.80, {"hu_sao": (0, 0, -.05, 0, 3)})]
    chieu = [(.20, {"ha": (0, 0, -.035), "P": (-.250, -.110, .300), "T": (.17, -.18, .33), "dau": (.12, 0, 0), "mat": (.12,), "hu_sao": (0, .36, .90, 0, 0)}),
             (.42, {"bay": (0, 0, .13), "ha": (0, 0, 0), "cT": (0, .05, .02, .5), "cP": (0, .02, .0, .5), "P": (-.225, -.070, .560), "vP": (0, -.10, 0), "T": (.225, -.070, .560), "dau": (-.20, 0, 0),
                    "nguc": (-.08, 0, 0), "mat": (1,), "hu_sao": (0, .40, .98, .52, .6)}),
             (.68, {"bay": (0, 0, .15), "hu_sao": (0, .40, 1.00, .58, 2.2)}),
             (.82, {"bay": (0, 0, 0), "cT": (0, 0, 0, 0), "cP": (0, 0, 0, 0), "ha": (0, 0, -.03), "P": (-.250, -.150, .38), "T": (.250, -.150, .38), "dau": (0, 0, 0), "nguc": (0, 0, 0), "hu_sao": (0, .36, .90, 0, 3)})]

    def phu(p, t, m):
        p.xoay("quy_dao", z=tau * t)
        for i in range(3):
            p.doi(f"den_{i + 1}", z=.025 * sin(tau * t + 2.1 * i))
        p.xoay("tua", .16 * m * sin(tau * t - .6), .10 * m * sin(tau * t))
        for s, n in HAI_BEN:
            p.xoay(f"bui_{n}", .05 * m * sin(tau * t - .9), s * .04 * m * sin(tau * t))
    nv.hoan_thien(dung, danh, chieu, phu)


# ===================================================================
#           BỒNG CHANH: xạ thủ, mũ chim bói cá, nỏ lông vũ
# ===================================================================
def bong_chanh():
    M = MAU_BONG_CHANH
    nv = Tuong("Bong Chanh", "bong-chanh", M, .98)
    d = nv.dau_nguoi(tai=False, may=.010, cuoi=.044, nghieng=.006)
    for s in (1, -1):   # tàn nhang
        for a, z in ((.045, .712), (.066, .700), (.055, .692)):
            nv.dan(d, (s * a, -1, z), (.0055, .0050, .002), "dau", "#b06a40", vl="da", chi_tiet=1)
    # Mũ trùm hình đầu chim bói cá
    def son(P, mau):
        k = np.clip((.755 - P[:, 2]) / .030, 0, 1) * np.clip((.13 - P[:, 1]) / .030, 0, 1)
        return mau * (1 - k[:, None]) + ma_mau(M["cam"]) * k[:, None]
    mu = nv.hoa([Bau((0, .050, .850), (.318, .285, .285), "dau", M["long"]), Bau((0, .070, .690), (.262, .205, .150), "dau", M["long"])], .016, 4, .32, vl="vai", son=son)
    for i, x in enumerate((-.115, -.04, .04, .115)):   # tóc mái
        nv.ong(cong([(x * .6, -.215, 1.00), (x, -.262, .935), (x * 1.35 + .012, -.262, .872)], 7), [(w, w * .5) for w in (.026, .038, .042, .040, .032, .020, .004)], "dau", M["toc"], canh=8, ngang=(1, 0, 0))
    # Mỏ dài làm vành mũ
    nv.ong(cong([(0, -.165, 1.030), (0, -.300, 1.020), (0, -.440, .990), (0, -.585, .940)], 11), [(.105 - .0100 * i, .050 - .0046 * i) for i in range(10)] + [(.005, .004)], "dau", M["mo"], "bong", canh=14, ngang=(1, 0, 0))
    nv.ong(cong([(0, -.170, .990), (0, -.290, .982), (0, -.420, .957), (0, -.535, .925)], 9), [(.088 - .0100 * i, .030 - .0034 * i) for i in range(8)] + [(.004, .003)], "dau", M["cam"], "bong", canh=12, ngang=(1, 0, 0))
    for s in (1, -1):   # mắt chim và vệt trắng trên mũ
        nv.dan(mu, (s * 1, -.085, 1.005), (.040, .040, .016), "dau", M["trang"], (-s, 0, 0))
        nv.dan(mu, (s * 1, -.090, 1.005), (.025, .025, .024), "dau", M["mo"], (-s, 0, 0))
        nv.dan(mu, (s * 1, -.098, 1.015), (.008, .008, .031), "dau", "#ffffff", (-s, 0, 0), chi_tiet=2)
        nv.dan(mu, (s * 1, .035, .825), (.075, .030, .010), "dau", M["trang"], (-s, 0, 0), vl="vai", nghieng=s * .35)
    for i, (g, dai) in enumerate(((.10, .20), (.50, .27), (.92, .30), (1.36, .27), (1.80, .20))):   # mào sau gáy
        doi = TRUC((0, .10 + .17 * sin(g), .875 + .235 * cos(g))) @ xoay(-g - .15, 0, 0) @ xoay(0, 0, pi / 2)
        nv.phien(la(dai, .062, 8, .5), .030, "mao", (M["ngoc"], M["long2"]) if i % 2 else (M["long"], M["long2"]), doi=doi)
    # Áo chẽn cam, khăn choàng lông vũ
    nv.than([(.225, .150, .125), (.235, .160, .134), (.290, .146, .122), (.360, .134, .112), (.440, .142, .114), (.495, .115, .092), (.540, .070, .066)], M["cam"])
    nv.ong([(0, 0, z) for z in (.292, .298, .326, .332)], [(.140, .116), (.154, .130), (.154, .130), (.140, .116)], "hong", M["giay"], canh=24, ngang=(1, 0, 0))
    nv.ong([(0, y, .312) for y in (-.120, -.146, -.150)], [.026, .025, .003], "hong", M["thep"], "bong", canh=12, ngang=(1, 0, 0))
    for hang, (z, R, dai, so) in enumerate(((.485, .150, .125, 13), (.525, .110, .105, 11))):
        for i in range(so):
            g = tau * (i + .5 * hang) / so
            doi = TRUC((R * sin(g) * 1.12, -R * cos(g) * .92, z)) @ xoay(0, 0, g) @ xoay(-.50 - .1 * hang, 0, 0) @ xoay(0, pi, 0)
            nv.phien(la(dai, .042, 6, .55), .014, "nguc", (M["ngoc"], M["long"]) if hang else (M["long"], M["long2"]), doi=doi)
    nv.vong((0, 0, .555), .085, .030, "nguc", M["trang"], n=25, canh=8)
    for s, n in ((1, "T"), (-1, "P")):   # đuôi áo hai vạt
        nv.phien(la(.235, .060, 8, .6), .016, "duoi", (M["long"], M["long2"]), doi=TRUC((s * .045, .125, .315)) @ xoay(.42, pi, 0) @ xoay(0, s * .16, 0))
    nv.tay(M["trang"], .78, .050, .056, mau_tay=M["giay"])
    nv.chan(M["quan"], M["giay"], "#3c241a", .060, M["trang"])
    # Ống tên sau lưng
    doi = TRUC((.045, .185, .400)) @ xoay(0, .45, 0)
    nv.ong([(0, 0, z) for z in (-.130, -.120, .110, .125)], [.040, .050, .056, .050], "nguc", lambda i, j: M["trang"] if i == 2 else M["giay"], canh=14, doi=doi)
    for x, y in ((-.02, .0), (.02, .015), (.005, -.02)):
        nv.ong([(x, y, .10), (x, y, .20)], .006, "nguc", M["go"], canh=6, doi=doi)
        for q in (0, pi / 2):
            nv.phien([(a, z + .15) for a, z in la(.07, .020, 5, .5)], .004, "nguc", M["cam"], doi=doi @ TRUC((x, y, 0)) @ xoay(0, 0, q))
    # Nỏ: báng gỗ, hai cánh là lông vũ xanh
    P = P0(ben(-1, TAY))
    no = TRUC(P)
    nv.ong([(0, .115, .020), (0, .060, .035), (0, -.02, .050), (0, -.160, .055), (0, -.250, .055)], [(.026, .046), (.024, .034), (.024, .030), (.022, .026), (.026, .028)], "no", M["go"], canh=10, ngang=(1, 0, 0), doi=no)
    nv.ong([(0, 0, .045), (0, .012, -.05)], [.020, .017], "no", M["giay"], canh=8, doi=no)
    nv.cau(P + (0, -.255, .060), (.038, .030, .038), "no", M["cam"], "bong", chi_tiet=2)
    for s in (1, -1):
        cv = cong([(s * .010, -.235, .062), (s * .130, -.265, .062), (s * .225, -.205, .062), (s * .285, -.120, .062)], 9)
        nv.ong(cv, [(.028 - .0022 * i, .014) for i in range(9)], "no", (M["thep"], M["long2"]), "bong", canh=8, ngang=(0, 0, 1), doi=no)
        for i in range(5):
            x, y = cv[2 + i][0], cv[2 + i][1]
            doi = no @ TRUC((x, y, .062)) @ xoay(0, 0, s * (.10 + .22 * i)) @ xoay(pi / 2 + .12, 0, 0) @ xoay(0, 0, 0)
            nv.phien(la(.125 - .010 * i, .026, 6, .5), .007, "no", (M["ngoc"], M["long"]) if i % 2 else (M["long"], M["long2"]), doi=doi)
        nv.ong([(s * .283, -.120, .064), (0, -.035, .078)], .0035, "no", M["trang"], canh=5, doi=no)
    nv.ong([(0, -.035, .084), (0, -.300, .084)], .008, "no", M["trang"], canh=6, doi=no)
    nv.ong([(0, -.295, .084), (0, -.312, .084), (0, -.365, .084)], [.004, .020, .002], "no", M["phep"], "phep", canh=8, doi=no)
    nv.xuong.update({"no": (tuple(P), tuple(P + (0, 0, .12)), "cang_tay_P"), "mao": ((0, .20, 1.0), (0, .32, 1.10), "dau"), "duoi": ((0, .12, .32), (0, .20, .12), "hong")})
    nv.vu_khi, nv.tay_theo, nv.kep = {"P": "no"}, "hong", ("no", P + (.030, -.120, .020))

    def ten(b, m):
        nv.ong([(0, .9, 0), (0, -.6, 0)], [.03, .07], b, "#ffffff", "phep", canh=6, doi=m)
        nv.ong([(0, -.55, 0), (0, -.62, 0), (0, -1.05, 0)], [.05, .20, .01], b, M["phep"], "phep", canh=8, doi=m)
        for q in range(4):
            nv.phien([(a + .10, z) for a, z in la(.75, .16, 6, .4)], .03, b, (M["phep"], M["long"]), "phep", m @ xoay(0, q * pi / 2, 0) @ TRUC((0, .20, 0)) @ xoay(-pi / 2, 0, 0))
    for i in range(3):
        nv.hieu_ung(f"hu_ten_{i + 1}", ten)

    N = (-.060, -.175, .395)
    an = (0, 0, -.05, 0, 0)
    dung = {"P": (-.085, -.150, .360), "vP": (.20, 0, .12), "nguc": (0, 0, -.42), "dau": (0, .03, .34), "cT": (.01, -.045, 0, 0), "cP": (-.01, .04, 0, 0)}
    ngam = {"P": N, "vP": (0, 0, 0), "nguc": (.05, 0, -.46), "dau": (.04, .10, .44), "ha": (0, -.01, -.020)}
    giat = {"P": (-.070, -.110, .425), "vP": (-.22, 0, 0), "nguc": (-.08, 0, -.50), "ha": (0, .025, -.015)}
    danh = [(.30, {**ngam, "hu_ten_1": (-.04, -.45, .56, 0, 0)}), (.44, {}), (.50, {**giat, "hu_ten_1": (-.04, -.70, .56, .16, 0)}), (.74, {**ngam, "hu_ten_1": (-.04, -2.0, .56, .16, 0)}), (.78, {"hu_ten_1": an})]
    chieu = [(.16, {"ha": (0, 0, -.050), "P": (-.080, -.140, .34), "vP": (.35, 0, 0), "dau": (.10, 0, .3)}),
             (.36, {"bay": (0, .08, .26), "ha": (0, 0, 0), "cT": (0, -.05, .03, -.3), "cP": (0, .09, .05, .6), "P": N, "vP": (.30, 0, 0), "nguc": (.10, 0, -.46), "dau": (.12, .06, .42),
                    **{f"hu_ten_{i + 1}": (-.04, -.40, .74, 0, (i - 1) * .30) for i in range(3)}}),
             (.42, {"P": (-.070, -.110, .43), "vP": (.08, 0, 0), **{f"hu_ten_{i + 1}": (-.04 + (i - 1) * .10, -.70, .68, .17, (i - 1) * .30) for i in range(3)}}),
             (.66, {"bay": (0, .12, .22), "P": N, "vP": (.25, 0, 0), **{f"hu_ten_{i + 1}": (-.04 + (i - 1) * .55, -2.0, .22, .17, (i - 1) * .30) for i in range(3)}}),
             (.70, {f"hu_ten_{i + 1}": (0, 0, -.05, 0, 0) for i in range(3)}),
             (.82, {"bay": (0, .02, 0), "ha": (0, 0, -.050), "cT": (.01, -.045, 0, 0), "cP": (-.01, .04, 0, 0)})]

    def phu(p, t, m):
        p.xoay("mao", .10 * m * sin(tau * t - .8))
        p.xoay("duoi", .10 * m * (1 + sin(tau * t - .5)), .05 * m * sin(tau * t))
    nv.hoan_thien(dung, danh, chieu, phu)


# ===================================================================
#             DẠ NGA: sát thủ, cánh ngài đêm, cặp liềm trăng
# ===================================================================
def da_nga():
    M = MAU_DA_NGA
    nv = Tuong("Da Nga", "da-nga", M, 1.0)
    nv.dau_nguoi(mui=False, may=.009, nghieng=.020, mieng=None, ma=False)
    # Khăn che nửa mặt dưới
    nv.hoa([Bau((0, -.040, .672), (.246, .216, .112), "dau", M["toi"])], .015, 3, .30, vl="vai")
    # Tóc ngắn rẽ lệch, ngọn xanh ánh trăng
    nv.hoa([Bau((0, .045, .848), (.294, .266, .262), "dau", M["toc"]), Bau((0, .120, .715), (.250, .150, .130), "dau", M["toc"])], .016, 4, .30, vl="vai")
    nv.toc_sau((M["toc"], M["toc2"]), 7, .575)
    for x0, x1, z1, w in ((.06, -.185, .860, .050), (.07, -.105, .878, .052), (.08, -.015, .900, .046), (.09, .215, .850, .054), (.09, .140, .885, .048)):
        y1 = -.268 * np.sqrt(1 - (x1 / .32) ** 2)
        o = nv.ong(cong([(x0, -.120, 1.070), ((x0 + x1) / 2, -.235, 1.000), (x1, y1, .930), (x1 * 1.12, y1 * 1.02, z1 - .03)], 10),
               [(w * k, w * k * .42) for k in (.5, .8, 1, 1.05, 1.05, 1, .9, .7, .42, .06)], "dau", M["toc"], canh=8, ngang=(1, 0, 0))
        nv.ngon(o, M["toc"], M["toc2"], .40)
    for s, n in HAI_BEN:
        nv.ong(cong([(s * .225, -.090, .930), (s * .282, -.085, .800), (s * .300, -.060, .680), (s * .335, -.050, .600)], 9),
               [(w, w * .6) for w in (.030, .044, .048, .046, .042, .035, .026, .015, .003)], "dau", (M["toc"], M["toc2"]), canh=8, ngang=(0, 1, 0))
        # Râu ngài hình lông chim
        r = cong([(s * .085, -.110, 1.075), (s * .150, -.170, 1.200), (s * .270, -.180, 1.285), (s * .385, -.140, 1.290)], 15)
        nv.ong(r, list(np.linspace(.013, .005, 15)), f"rau_{n}", M["long"], canh=6)
        for i in range(3, 15):
            tt = r[i] - r[i - 1]
            g = np.arctan2(tt[0], tt[2])
            dai = .062 * sin(pi * (i - 1) / 15) + .012
            for h in (1, -1):
                nv.phien(la(dai, .011, 3, .4), .004, f"rau_{n}", M["canh2"], doi=TRUC(r[i]) @ xoay(0, g + h * .95, 0))
        nv.xuong[f"rau_{n}"] = ((s * .085, -.110, 1.07), (s * .27, -.18, 1.285), "dau")
    # Áo bó, thắt lưng, vạt áo nhọn
    nv.than([(.225, .140, .118), (.235, .150, .126), (.290, .132, .110), (.350, .118, .100), (.440, .136, .108), (.495, .112, .090), (.540, .068, .064)], M["toi"])
    for k, z in enumerate((.300, .325)):
        nv.ong([(0, 0, z + h) for h in (-.012, -.008, .008, .012)], [(.126, .106), (.140, .120), (.140, .120), (.126, .106)], "hong", M["dom"] if k else M["canh"], canh=22, ngang=(1, 0, 0))
    for y, g in ((-.122, .16), (.118, -.16)):   # vạt áo trước, sau: hai lớp nhọn
        for dai, rong, mau, lech in ((.215, .078, M["dom"], 0), (.170, .056, M["toi"], .010)):
            nv.phien(la(dai, rong, 8, .30), .010, "hong", mau, doi=TRUC((0, y + (lech if y > 0 else -lech), .305)) @ xoay(g, pi, 0))
    nv.phien(sao(4, .040, .013), .014, "nguc", M["canh2"], "phep", TRUC((0, -.112, .405)))
    # Cổ lông bông xù
    ds = []
    for i in range(14):
        g = tau * i / 14
        ds.append(Bau((.125 * sin(g), -.105 * cos(g), .535 + .012 * (i % 2)), (.050, .048, .046), "nguc", M["long"]))
    nv.hoa(ds, .011, 1, .26, vl="vai")
    nv.tay(M["toi"], .50, .048, .050, mau_tay=M["toi2"])
    for s, n in HAI_BEN:   # băng quấn cẳng tay
        b, c = (P0(ben(s, x)) for x in (KHUYU, TAY))
        for u in (.16, .34, .52, .70):
            q = b + (c - b) * u
            nv.ong([q - (c - b) * .075, q - (c - b) * .05, q + (c - b) * .05, q + (c - b) * .075], [.040, .046, .045, .039], f"cang_tay_{n}", M["long"], canh=10)
    nv.chan(M["toi2"], M["toi"], M["dom"], .055, M["canh"])
    # Cánh ngài: cánh trên, cánh dưới có đuôi dài, đốm mắt
    tren = [(0, -.02), (.05, .12), (.17, .245), (.32, .315), (.45, .315), (.44, .22), (.37, .10), (.27, .0), (.13, -.07)]
    duoi = [(0, .02), (.12, .02), (.25, -.03), (.315, -.13), (.27, -.22), (.245, -.31), (.275, -.40), (.235, -.43), (.180, -.35), (.150, -.24), (.05, -.14)]
    for s, n in HAI_BEN:
        for ten, vien, z, k, t in (("tren", tren, .455, .90, (.24, .13)), ("duoi", duoi, .400, .86, (.17, -.11))):
            b = f"canh_{ten}_{n}"
            G = P0((s * .035, .135, z))
            m = TRUC(G) @ xoay(0, 0, s * .22) @ Matrix.Diagonal((s * k, 1, k, 1))
            nv.phien(khep(vien, 40), .012, b, (M["canh2"], M["canh"]), "vai", m, tam=t)
            cv = [q for q in khep(vien, 40)]
            nv.ong([(x, 0, y) for x, y in cv + cv[:1]], .0085, b, M["dom"], canh=5, doi=m)
            o = (.300, .190) if ten == "tren" else (.195, -.105)
            for h in (-1, 1):
                for r_, mau, y in ((.050, M["dom"], .010), (.034, M["canh2"], .013), (.018, M["toi2"], .016)):
                    nv.ong([(o[0], h * (y - .006), o[1]), (o[0], h * y, o[1]), (o[0], h * (y + .001), o[1])], [r_, r_, .003], b, mau, "vai", canh=16, ngang=(1, 0, 0), doi=m)
            nv.xuong[b] = (tuple(G), tuple(G + (s * .22, .03, .10 if ten == "tren" else -.10)), "nguc")
    # Cặp liềm trăng khuyết
    for s, n in HAI_BEN:
        T = P0(ben(s, TAY))
        b = f"liem_{n}"
        nv.ong([T + (0, 0, z) for z in (-.085, -.075, .075, .085)], [.014, .020, .020, .014], b, M["dom"], canh=10)
        nv.cau(T + (0, 0, -.095), (.021, .021, .021), b, M["canh"], "bong", chi_tiet=2)
        g = np.linspace(-.35, 2.75, 19)
        R, w = .150, [max(.004, .046 * sin(pi * min(1, (i + 2.5) / 20.5)) ** .8) for i in range(19)]
        nv.ong([T + (0, -.120 + R * cos(a) * 1.0, .115 + R * sin(a) * 1.0 + .02) for a in g], [(k, .0085) for k in w], b,
               lambda i, j: M["canh2"] if 3 <= j <= 5 else M["thep"], "bong", canh=8, ngang=(0, .01, 1))
        nv.cau(T + (0, .0, .088), (.026, .032, .020), b, M["canh"], "bong", chi_tiet=2)
        nv.xuong[b] = (tuple(T), tuple(T + (0, 0, .12)), f"cang_tay_{n}")
    nv.vu_khi = {"T": "liem_T", "P": "liem_P"}

    def chem(b, m):   # vệt chém hình trăng khuyết, nằm ngang trước mặt
        g = np.linspace(-.25, pi + .25, 25)
        nv.ong([(cos(a), -sin(a), 0) for a in g], [(.17 * sin(pi * i / 24) ** .7 + .004, .025) for i in range(25)], b, lambda i, j: "#ffffff" if j in (0, 7) else M["phep"], "phep", canh=8, doi=m)
    nv.hieu_ung("hu_chem", chem)

    dung = {"T": (.245, -.130, .300), "P": (-.245, -.130, .300), "vT": (.75, .30, .10), "vP": (.75, -.30, -.10), "ha": (0, 0, -.018), "nguc": (.10, 0, 0), "dau": (-.08, 0, 0),
            "cT": (.02, -.045, 0, 0), "cP": (-.02, .045, 0, 0)}
    danh = [(.26, {"P": (-.250, .070, .470), "vP": (-.2, -.7, -.5), "nguc": (.02, 0, -.55), "dau": (-.03, 0, .40), "ha": (0, .02, -.035), "hu_chem": (0, -.10, .45, 0, -1.2)}),
            (.42, {"P": (.040, -.270, .380), "vP": (1.4, .2, .9), "nguc": (.16, 0, .50), "dau": (-.1, 0, -.35), "ha": (0, -.05, -.040), "hu_chem": (0, -.12, .42, .52, .3)}),
            (.52, {"hu_chem": (0, -.12, .42, .56, .9)}), (.56, {"hu_chem": (0, 0, -.05, 0, .9)}),
            (.68, {"T": (-.030, -.270, .420), "vT": (1.4, -.2, -.9), "nguc": (.16, 0, -.45), "dau": (-.1, 0, .32), "P": (-.20, .02, .36), "vP": (.4, -.6, -.3)}), (.78, {})]
    vong = 2 * tau
    chieu = [(.16, {"ha": (0, .02, -.060), "T": (.17, -.18, .33), "P": (-.17, -.18, .33), "nguc": (.28, 0, 0), "dau": (-.05, 0, 0), "mat": (.45,), "hu_chem": (0, 0, .45, 0, 0)}),
             (.32, {"bay": (0, -.05, .24), "ha": (0, 0, 0), "quay": (.6,), "T": (.29, -.02, .46), "P": (-.29, -.02, .46), "vT": (1.5, 0, .9), "vP": (1.5, 0, 2.2), "nguc": (.08, 0, 0), "cT": (0, .06, .05, .6), "cP": (0, .02, .02, .5),
                    "mat": (1,), "hu_chem": (0, 0, .45, .50, 0)}),
             (.68, {"quay": (vong - .3,), "hu_chem": (0, 0, .45, .66, 0)}),
             (.76, {"quay": (vong,), "bay": (0, 0, 0), "ha": (0, 0, -.055), "cT": (.03, -.055, 0, 0), "cP": (-.03, .055, 0, 0), "hu_chem": (0, 0, .30, 0, 0), "T": (.29, .06, .36), "P": (-.29, .06, .36),
                    "vT": (.9, .8, .1), "vP": (.9, -.8, -.1), "nguc": (.22, 0, 0), "dau": (-.15, 0, 0)})]

    def phu(p, t, m):
        q = 1 if m == 1 else 2
        for s, n in HAI_BEN:
            v = sin(tau * q * t)
            p.xoay(f"canh_tren_{n}", 0, -s * .04 * m * v, s * (.10 + .16 * m * v))
            p.xoay(f"canh_duoi_{n}", 0, s * .03 * m * sin(tau * q * t - .7), s * (.06 + .13 * m * sin(tau * q * t - .7)))
            p.xoay(f"rau_{n}", .07 * m * sin(tau * t - .5), s * .05 * m * sin(tau * t))
    nv.hoan_thien(dung, danh, chieu, phu)


# ===================================================================
#               ÔNG TRÀ: hỗ trợ, cụ rùa pha trà
# ===================================================================
def ong_tra():
    M = MAU_ONG_TRA
    nv = Tuong("Ong Tra", "ong-tra", M, 1.02, .035, .020)
    d = nv.hoa([Bau((0, .0, .825), (.262, .245, .235), "dau", M["da"]), Bau((0, -.105, .735), (.215, .195, .125), "dau", M["da"]), Bau((0, -.070, .665), (.180, .150, .085), "dau", M["bung"])],
               .015, 5, .36)
    nv.ong([(0, .01, .47), (0, 0, .55), (0, 0, .66)], [.090, .080, .085], [(0, "nguc"), (.4, "nguc"), (.8, "dau")], M["da"], "da", 14)
    nv.mat_mui(d, may=0, mi=False, z=.828, x=.118, mieng=.690, cuoi=.095)
    for s, n in HAI_BEN:
        nv.dan(d, (s * .026, -1, .772), (.008, .006, .004), "dau", "#3f5a30", chi_tiet=1)
        # Lông mày bạc dài rủ xuống, ria dài
        nv.ong(cong([(s * .062, -.262, .905), (s * .125, -.262, .932), (s * .205, -.215, .905), (s * .262, -.170, .820), (s * .275, -.160, .735)], 13),
               [.014, .022, .026, .027, .027, .026, .025, .023, .021, .018, .014, .009, .002], f"may_{n}", M["may"], canh=8)
        nv.ong(cong([(s * .020, -.300, .728), (s * .085, -.300, .716), (s * .140, -.270, .665), (s * .155, -.255, .585)], 10),
               [.012, .017, .019, .019, .018, .016, .014, .011, .007, .002], f"may_{n}", M["may"], canh=8)
        nv.xuong[f"may_{n}"] = ((s * .15, -.25, .92), (s * .27, -.17, .74), "dau")
    nv.ong(cong([(0, -.215, .625), (0, -.245, .560), (0, -.235, .480), (0, -.225, .420)], 9), [(.050, .034), (.062, .040), (.064, .040), (.058, .036), (.050, .030), (.040, .025), (.028, .019), (.016, .012), (.003, .003)],
           [(0, "dau"), (.35, "dau"), (.7, "rau")], M["may"], canh=12, ngang=(1, 0, 0))
    # Khăn đóng nhiều lớp và búp trà một tôm hai lá
    for k in range(4):
        z = .935 + .034 * k
        nv.ong([((.262 - .010 * k) * cos(g), .014 + (.246 - .010 * k) * sin(g), z + .010 * sin(g)) for g in np.linspace(0, tau, 37)], .025, "dau", M["khan"] if k % 2 else "#6a4a80", canh=8)
    nv.ong([(0, .014, z) for z in (.93, 1.035, 1.066, 1.082, 1.088)], [(.235, .22), (.222, .207), (.165, .155), (.085, .08), (.01, .01)], "dau", M["khan"], canh=20, ngang=(1, 0, 0))
    nv.ong(cong([(0, .01, 1.075), (.006, .0, 1.125), (0, .0, 1.175)], 6), .012, "bup", M["la"], canh=8)
    nv.phien(la(.125, .026, 7, .4), .020, "bup", (M["la2"], M["la2"]), doi=TRUC((0, 0, 1.165)), mep=.5)
    for s in (1, -1):
        nv.phien(la(.215, .060, 9, .45), .014, "bup", (M["la2"], M["la"]), doi=TRUC((0, 0, 1.150)) @ xoay(.10, s * 1.02, 0))
        nv.ong([(0, -.013, .01), (0, -.017, .10), (0, -.006, .20)], .004, "bup", M["la2"], canh=5, doi=TRUC((0, 0, 1.150)) @ xoay(.10, s * 1.02, 0))
    # Thân, yếm bụng, áo ghi lê, mai rùa
    nv.than([(.215, .150, .130), (.228, .178, .155), (.290, .194, .172), (.360, .192, .170), (.440, .170, .145), (.500, .125, .105), (.540, .085, .080)], M["da"])
    b = nv.hoa([Bau((0, -.060, .345), (.160, .135, .155), "hong", M["bung"])], .013, 2, .28)
    for z in (.275, .345, .415):
        nv.net(b, [(x, -1, z - .010 * (1 - (x / .13) ** 2)) for x in np.linspace(-.125, .125, 9)], .0045, "hong", "#c9b277", noi=.001)
    mai = nv.hoa([Bau((0, .150, .375), (.268, .195, .262), "hong", M["mai2"])], .017, 3, .36, vl="vai")
    nv.ong([(.272 * cos(g), .118 + .012 * abs(sin(g)), .375 + .268 * sin(g)) for g in np.linspace(0, tau, 45)], (((.036, .030),) * 45), "hong", M["vien"], canh=8, ngang=(0, 1, 0))
    for x, z, r in [(0, .375, .088)] + [(.158 * cos(g), .375 + .158 * sin(g), .070) for g in np.linspace(pi / 6, tau + pi / 6, 7)[:-1]]:
        vt, ph = nv.cham(mai, (x, 1, z), (0, -1, 0))   # vảy lục giác ốp theo mặt mai
        doi = TRUC(vt - ph * .006) @ Vector((0, 1, 0)).rotation_difference(ph).to_matrix().to_4x4()
        nv.phien(sao(3, r, r), .026, "hong", (M["vien"], M["mai"]), doi=doi, mep=.45)
    for s in (1, -1):   # quai đeo mai
        nv.ong(cong([(s * .115, .070, .535), (s * .140, -.090, .500), (s * .165, -.150, .400), (s * .185, -.110, .280), (s * .185, .04, .235)], 13), [(.022, .010)] * 13, [(0, "nguc"), (.4, "nguc"), (.8, "hong")], M["khan"], canh=8, ngang=(1, 0, .2))
    nv.tay(M["khan"], .40, .062, .070, mau_tay=M["da"])
    nv.chan(M["da"], "#b98a4e", "#6b4526", .070, M["vien"])
    nv.ong(cong([(0, .240, .180), (0, .320, .120), (0, .365, .130)], 7), [.045, .040, .034, .027, .020, .012, .003], "hong", M["da"], "da", canh=10)
    # Ấm trà đất nung lớn (tay phải): tay cầm quai, vòi chĩa vào trong
    P = P0(ben(-1, TAY, .035))
    A = P + (.0, -.02, -.120)
    than_am = [(-.088, .062), (-.080, .080), (-.045, .112), (0, .122), (.040, .108), (.068, .074), (.076, .060)]
    nv.ong([A + (0, 0, z) for z, _ in than_am], [r for _, r in than_am], "am", lambda i, j: M["am2"] if i in (0, 5) else M["am"], canh=22)
    nv.ong([A + (0, 0, z) for z in (.074, .084, .098, .104)], [.066, .064, .035, .010], "am", M["am"], canh=16)
    nv.cau(A + (0, 0, .112), (.017, .017, .015), "am", M["vien"], "bong", chi_tiet=2)
    nv.ong(cong([A + (.095, 0, -.030), A + (.160, 0, -.005), A + (.180, 0, .055), A + (.222, 0, .088)], 9), [.034, .030, .027, .024, .022, .020, .019, .019, .020], "am", M["am"], canh=10, mep=.007)
    nv.ong(cong([A + (.080, 0, .055), A + (.070, 0, .120), P + (0, -.02, .010), A + (-.070, 0, .120), A + (-.080, 0, .055)], 15), .0125, "am", M["am2"], canh=8)
    nv.phien(la(.115, .036, 8, .45), .010, "am", (M["la2"], M["la"]), doi=TRUC(A + (-.035, -.120, -.045)) @ xoay(.0, .75, 0))
    # Chén trà men ngọc (tay trái)
    T = P0(ben(1, TAY, .035))
    C = T + (0, -.045, .050)
    nv.ong([C + (0, 0, z) for z in (-.042, -.036, -.028, 0, .032, .040)], [.026, .030, .034, .054, .064, .060], "chen", lambda i, j: M["la"] if i == 3 else M["men"], "bong", canh=18)
    nv.ong([C + (0, 0, .034), C + (0, 0, .042)], [.050, .054], "chen", M["tra"], "phep", canh=16)
    nv.xuong.update({"am": (tuple(P), tuple(P + (0, 0, .10)), "cang_tay_P"), "chen": (tuple(T), tuple(T + (0, 0, .10)), "cang_tay_T"),
                     "bup": ((0, .01, 1.05), (0, 0, 1.20), "dau"), "rau": ((0, -.24, .56), (0, -.225, .42), "dau")})
    nv.vu_khi = {"P": "am", "T": "chen"}

    # Dòng trà: cột thẳng dài 1 đơn vị, lúc rót được kéo từ vòi ấm xuống chén
    nv.hieu_ung("tra_rot", lambda b, m: nv.ong([(0, 0, 0), (0, 0, -.5), (0, 0, -1)], [1, .8, .7], b, M["tra"], "phep", canh=8, doi=m))
    voi = Vector(A + (.226, 0, .092))

    def vong_la(b, m):   # vòng lá trà chữa thương
        for i in range(8):
            g = tau * i / 8
            nv.phien(la(.50, .13, 7, .45), .045, b, ("#e8ffb0", M["phep"]) if i % 2 else (M["la2"], M["la"]), "phep", m @ TRUC((cos(g), sin(g), .10 * (i % 2))) @ xoay(0, 0, g) @ xoay(-.9, .35, 0))
        nv.vong((0, 0, -.10), .92, ((.05, .02),) * 41, b, M["phep"], "phep", m, n=41, canh=6)
    nv.hieu_ung("hu_la", vong_la)

    dung = {"P": (-.285, -.120, .375), "vP": (0, 0, -.35), "T": (.215, -.210, .360), "nguc": (.05, 0, 0), "dau": (0, -.03, 0), "mat": (.72,)}
    danh = [(.30, {"P": (-.280, .040, .450), "vP": (0, .30, -.9), "nguc": (0, 0, -.40), "dau": (0, 0, .28)}),
            (.50, {"P": (-.140, -.260, .450), "vP": (0, .75, 1.35), "nguc": (.12, 0, .35), "dau": (0, 0, -.22), "ha": (0, -.03, -.02), "mat": (1,), "hu_la": (0, -.65, .40, .05, 0)}),
            (.72, {"hu_la": (0, -1.25, .35, .17, 4)}), (.80, {"hu_la": (0, 0, -.05, 0, 4)})]
    chieu = [(.22, {"T": (.200, -.200, .400), "P": (-.170, -.215, .590), "vP": (0, .10, 0), "dau": (.12, 0, 0), "nguc": (.05, 0, .06)}),
             (.32, {"vP": (0, .62, -.10)}), (.56, {}),
             (.64, {"vP": (0, .10, 0)}),
             (.74, {"T": (.200, -.180, .600), "P": (-.290, -.080, .400), "vP": (0, 0, -.35), "nguc": (-.08, 0, 0), "dau": (-.14, 0, 0), "mat": (.10,), "hu_la": (0, 0, .10, .52, 1.5)}),
             (.90, {"hu_la": (0, 0, .85, .56, 4)}), (.94, {"hu_la": (0, 0, .95, 0, 4.5), "mat": (.72,)})]

    def phu(p, t, m):
        p.xoay("bup", .06 * m * sin(tau * t - .9), .09 * m * sin(tau * t))
        p.xoay("rau", .08 * m * sin(tau * t - .7), 0)
        for s, n in HAI_BEN:
            p.xoay(f"may_{n}", .03 * m * sin(tau * t - .6), s * .03 * m * sin(tau * t))

    def rot(p, t):
        """Chén tự bay ra hứng dưới vòi ấm, trà chảy xuống, rồi chén bay về tay."""
        bay = muot(.12, .28, t) - muot(.60, .74, t)
        chay = muot(.30, .35, t) - muot(.53, .58, t)
        o_tay, dau_voi = p.bien("chen"), p.bien("am") @ voi
        hung = Vector((dau_voi.x + .015, min(dau_voi.y, -.290), dau_voi.z - .130))
        p.dat("chen", o_tay.lerp(TRUC(hung - Vector(C)), bay))
        day = p.bien("chen") @ Vector(C + (0, 0, .03))
        huong = day - dau_voi
        goc_ = Vector(nv.xuong["tra_rot"][0])
        p.doi("tra_rot", *(dau_voi - goc_))
        p.q["tra_rot"] = Vector((0, 0, -1)).rotation_difference(huong).to_matrix()
        p.gian("tra_rot", max(.01, chay * .017 * 50), max(.01, chay * huong.length * 50))
    nv.hoan_thien(dung, danh, chieu, phu, rot)


TAT_CA = {"dong-co": dong_co, "dang-vy": dang_vy, "bong-chanh": bong_chanh, "da-nga": da_nga, "ong-tra": ong_tra}

if __name__ == "__main__":
    for thu_muc in ("file-blender", "mo-hinh"):
        (GOC / thu_muc / "tuong-co").mkdir(parents=True, exist_ok=True)
    chon = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else CHON
    for ten in chon or TAT_CA:
        TAT_CA[ten]()
