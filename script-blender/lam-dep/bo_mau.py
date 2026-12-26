"""Hãng nào dùng khuôn nào."""
import dang_xe as dx
import hai_banh as hb
import nha_pho
import nha_lau
import ruot
import van_tai
import xe_day as xd

# tên khuôn: (cách nướng, hàm dựng, cỡ ảnh nướng)
KHUON = {
    "xe-con": ("xe", dx.tao(dx.XeCon)),
    "xe-sang": ("xe", dx.tao(dx.XeSang)),
    "xe-the-thao": ("xe", dx.tao(dx.TheThao)),
    "xe-mui-tran": ("xe", dx.tao(dx.MuiTran)),
    "xe-dia-hinh": ("xe", dx.tao(dx.DiaHinh)),
    "xe-ban-tai": ("xe", dx.tao(dx.BanTai)),
    "xe-mui-bat": ("xe", dx.tao(dx.MuiBat)),
    "xe-nho": ("xe", dx.tao(dx.XeNho)),
    "xe-buyt": ("xe", van_tai.xe_buyt),
    "xe-tai": ("xe", van_tai.xe_tai),
    "mao-taxi": ("xe", van_tai.mao_taxi, 256),
    "tay-ga": ("xe", hb.tay_ga, 1024),
    "tay-ga-co": ("xe", hb.tay_ga_co, 1024),
    "xe-so": ("xe", hb.xe_so, 1024),
    "con-tay": ("xe", hb.con_tay, 1024),
    "mo-to": ("xe", hb.mo_to, 1024),
    "xe-dap": ("xe", hb.xe_dap, 1024),
    "thung-hang": ("xe", hb.thung_hang, 256),
    "nha-lau": ("quan", nha_lau.dung),
    "nha-ong": ("quan", nha_pho.nha_ong),
    "nha-ngoi": ("quan", nha_pho.nha_ngoi),
    "nha-tret": ("quan", nha_pho.nha_tret),
    "nha-lon": ("quan", nha_pho.nha_lon),
    "ruot-ca-phe": ("quan", ruot.ca_phe),
    "ruot-tra-sua": ("quan", ruot.tra_sua),
    "ruot-an-nhanh": ("quan", ruot.an_nhanh),
    "ruot-pho-bun": ("quan", ruot.pho_bun),
    "ruot-thoi-trang": ("quan", ruot.thoi_trang),
    "ruot-sieu-thi": ("quan", ruot.sieu_thi),
    "xe-o": ("quan", xd.xe_o, 1536),
    "xe-mai": ("quan", xd.xe_mai, 1536),
    "xe-kinh": ("quan", xd.xe_kinh, 1536),
    "xe-keo": ("quan", xd.xe_keo, 1536),
    "xe-pho": ("quan", xd.xe_pho),
    **{f"do-{ten}": ("quan", xd.bay(ham, khung, y), 1024) for ten, ham, khung, y in (
        ("ga-nuong", xd.ga_nuong, xd.xe_mai, xd.YQ), ("xien-nuong", xd.xien_nuong, xd.xe_mai, xd.YQ), ("khoai-lac", xd.khoai_lac, xd.xe_mai, xd.YQ), ("banh-cuon", xd.banh_cuon, xd.xe_mai, xd.YQ), ("banh-xeo", xd.banh_xeo, xd.xe_mai, xd.YQ),
        ("ca-phe", xd.ca_phe, xd.xe_o, xd.YQ), ("trai-cay", xd.trai_cay, xd.xe_o, xd.YQ), ("che", xd.che, xd.xe_o, xd.YQ), ("da-bao", xd.da_bao, xd.xe_o, xd.YQ),
        ("banh-mi", xd.banh_mi, xd.xe_kinh, 0), ("ga-ran", xd.ga_ran, xd.xe_kinh, 0), ("xuc-xich", xd.xuc_xich, xd.xe_kinh, 0), ("ca-vien", xd.ca_vien, xd.xe_keo, 0), ("kem", xd.kem, xd.xe_keo, 0))},
}


# khung xe đẩy và đồ bày: mã hãng -> (khung, bộ đồ)
XE_DAY = {
    "lua-rom": ("xe-mai", "ga-nuong"), "than-hong": ("xe-mai", "xien-nuong"), "bo-de": ("xe-mai", "khoai-lac"), "lua-mong": ("xe-mai", "banh-cuon"), "chao-gang": ("xe-mai", "banh-xeo"),
    "giot-dang": ("xe-o", "ca-phe"), "ghe-coc": ("xe-o", "ca-phe"), "vot-khuya": ("xe-o", "ca-phe"), "quang-ganh": ("xe-o", "trai-cay"), "thung-day": ("xe-o", "trai-cay"),
    "la-dua": ("xe-o", "che"), "che-ba-tang": ("xe-o", "che"), "da-bao-co-ut": ("xe-o", "da-bao"),
    "banh-mi-chuong-xe": ("xe-kinh", "banh-mi"), "mo-nhon": ("xe-kinh", "banh-mi"), "trong-choai": ("xe-kinh", "ga-ran"), "phi-thuyen": ("xe-kinh", "xuc-xich"),
    "bong-bong": ("xe-keo", "ca-vien"), "kem-canh-cut": ("xe-keo", "kem"), "pho-khoi-som": ("xe-pho",), "go-nhip": ("xe-pho",),
}
NHA = {"pho-a": "nha-ong", "pho-d": "nha-lau", "pho-e": "nha-ngoi"}
XE = {"xe-the-thao": "xe-the-thao", "xe-mui-tran": "xe-mui-tran", "xe-dien": "xe-nho", "xe-buyt": "xe-buyt", "xe-tai": "xe-tai", "xe-tay-ga": "tay-ga", "xe-may": "xe-so", "xe-dap": "xe-dap"}
RIENG = {"trau-vang": "xe-ban-tai", "chau-chau": "xe-mui-bat", "song-ca": "xe-dia-hinh", "kim-quy": "xe-dia-hinh", "son-duong": "xe-dia-hinh", "deo-gio": "xe-dia-hinh", "guoc-moc": "tay-ga-co", "ve-sau": "con-tay", "ngua-go": "con-tay", "chop-be": "mo-to"}


def ghep(hang):
    """Các khuôn của một hãng: tên, hoặc (tên, vị trí, góc xoay quanh trục đứng)."""
    goc, loai = hang["mo_hinh_goc"].rsplit("/", 1)[-1], hang["loai"]
    if hang["ma"] in XE_DAY:
        khung, *do = XE_DAY[hang["ma"]]
        return [khung, *(f"do-{k}" for k in do)]
    if goc in NHA:
        return [NHA[goc], f"ruot-{loai}"]
    if goc == "nha-ong-tret":  # nhà cũ lùi vào 0,9 m
        return [("nha-tret", (0, .9, 0), 0), (f"ruot-{loai}", (0, .9, 0), 0)]
    if goc == "nha-pho-bien":  # hai gian
        return ["nha-lon", (f"ruot-{loai}", (-2.62, 0, 0), 0), (f"ruot-{loai}", (2.62, 0, 0), 0)]
    if loai == "van-tai" and goc == "xe-con":
        return ["xe-con", ("mao-taxi", (0, .15, 1.555), 0)]
    if hang["ma"] == "ong-tho":
        return ["xe-so", ("thung-hang", (0, .74, .735), 0)]
    return [RIENG.get(hang["ma"]) or XE.get(goc) or {"o-to-sang": "xe-sang"}.get(loai, "xe-con")]
