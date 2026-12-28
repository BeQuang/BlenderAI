"""
Ve texture 2D phong cach Anime / Genshin Impact (sach se, bo net, khong nhieu anh chup that)
cho nhan vat Xuan Linh:
  - face_genshin.png : Da min am, ma hong nhe, long may ro net, mat anime long lanh, nu cuoi than thien + not ruoi dac trung duoi khoe mieng phai (ben trai tren anh)
  - eye_genshin.png  : Trong mat anime nhieu lop (iris gradient nau am + highlight + rim)
  - polo_genshin.png : Ao polo xanh navy dam + duong chi may + shading nep gap nhe
  - pants_genshin.png: Quan kaki be sang + duong chi + gradient nhe
  - hair_genshin.png : Van soi toc anime mem mai + dai sang angel-ring
"""

import math
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter


def make_face_texture(out_path, size=1024):
    """
    UV mat: chieu phang (front-projected) vao trung tam anh:
      u = 0.5 la truc giua mat, v = 0.5 la tam mat (cao do song mui/mat).
      v tang len tren (PIL y = (1 - v) * size).
    """
    # Nen da am kieu Genshin (vang hong tuoi, sach se)
    arr = np.zeros((size, size, 3), dtype=np.float32)
    arr[:, :] = (244, 212, 189)

    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    u = xx / size
    v = 1.0 - yy / size

    # Gradient nhe: tran & cam hoi am, hai ben ma & go ma hong dao nhe
    # Ma hong (cheek blush) duoi mat mot chut (v ~ 0.44, |u - 0.5| ~ 0.14)
    blush_l = np.exp(-(((u - 0.365) / 0.068) ** 2 + ((v - 0.435) / 0.038) ** 2))
    blush_r = np.exp(-(((u - 0.635) / 0.068) ** 2 + ((v - 0.435) / 0.038) ** 2))
    blush = np.clip(blush_l + blush_r, 0, 1)
    arr[..., 0] = arr[..., 0] * (1 - 0.02 * blush) + 250 * (0.02 * blush)
    arr[..., 1] = arr[..., 1] * (1 - 0.14 * blush) + 155 * (0.14 * blush)
    arr[..., 2] = arr[..., 2] * (1 - 0.16 * blush) + 148 * (0.16 * blush)

    # Song mui hong nhe + bong duoi chot mui
    nose_tip = np.exp(-(((u - 0.5) / 0.022) ** 2 + ((v - 0.452) / 0.014) ** 2))
    arr[..., 1] -= 10 * nose_tip
    arr[..., 2] -= 12 * nose_tip

    # Bong mem duoi cam va hai ben co
    neck_sh = np.clip((0.26 - v) / 0.12, 0, 1)
    arr[..., 0] -= 16 * neck_sh
    arr[..., 1] -= 22 * neck_sh
    arr[..., 2] -= 20 * neck_sh

    # Vung mat (eye socket) hoi hong am nhe
    for ex in (0.378, 0.622):
        sock = np.exp(-(((u - ex) / 0.065) ** 2 + ((v - 0.525) / 0.035) ** 2))
        arr[..., 1] -= 8 * sock
        arr[..., 2] -= 10 * sock

    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")
    draw = ImageDraw.Draw(img, "RGBA")

    def P(uu, vv):
        return (uu * size, (1.0 - vv) * size)

    # 1. Long may dac trung cua Xuan Linh (dam, thang hoi cong duoi, tuoi tre)
    for side in (-1, 1):
        cx = 0.5 + side * 0.122
        pts = [
            P(cx - side * 0.062, 0.592),
            P(cx - side * 0.010, 0.606),
            P(cx + side * 0.056, 0.600),
            P(cx + side * 0.072, 0.586),
            P(cx + side * 0.050, 0.583),
            P(cx - side * 0.010, 0.589),
            P(cx - side * 0.060, 0.579),
        ]
        draw.polygon(pts, fill=(38, 30, 28, 235))

    # 2. Mat anime Genshin (ve truc tiep sac net + phan mat 3D se long lanh them)
    for side in (-1, 1):
        cx = 0.5 + side * 0.122
        cy = 0.518
        rx = 0.056
        ry = 0.036

        # Long trang (sclera) hoi xanh am o phia tren (bong mi tren!)
        bbox = [P(cx - rx, cy + ry), P(cx + rx, cy - ry)]
        draw.ellipse(bbox, fill=(252, 250, 248, 255))
        # Bong do mi tren tren long trang
        sh_box = [P(cx - rx * 1.05, cy + ry * 1.05), P(cx + rx * 1.05, cy + ry * 0.15)]
        draw.pieslice(sh_box, 180, 360, fill=(215, 206, 218, 175))

        # Trong mat (Iris) - nau den am kieu Genshin voi 3 tang mau
        ir_x = rx * 0.62
        ir_y = ry * 0.90
        draw.ellipse([P(cx - ir_x, cy + ir_y), P(cx + ir_x, cy - ir_y)], fill=(42, 28, 24, 255))
        # Tang giua nau hổ phách ấm ở nửa dưới (rất đặc trưng Genshin!)
        draw.pieslice(
            [P(cx - ir_x * 0.84, cy + ir_y * 0.82), P(cx + ir_x * 0.84, cy - ir_y * 0.86)],
            15, 165, fill=(118, 72, 48, 235)
        )
        draw.pieslice(
            [P(cx - ir_x * 0.66, cy + ir_y * 0.55), P(cx + ir_x * 0.66, cy - ir_y * 0.78)],
            25, 155, fill=(168, 112, 74, 210)
        )
        # Dong tu (Pupil)
        pu_x, pu_y = ir_x * 0.44, ir_y * 0.46
        draw.ellipse([P(cx - pu_x, cy + pu_y), P(cx + pu_x, cy - pu_y)], fill=(20, 14, 14, 255))

        # Catchlights (cham sang long lanh kieu Genshin)
        hl1_x = cx - side * 0.012 if side == -1 else cx - 0.012
        draw.ellipse([P(hl1_x - 0.011, cy + 0.016), P(hl1_x + 0.011, cy - 0.002)], fill=(255, 255, 255, 248))
        draw.ellipse([P(cx + 0.013, cy - 0.006), P(cx + 0.022, cy - 0.015)], fill=(255, 245, 235, 220))

        # Duong mi tren day & bo cong dep (eyeliner + lashes)
        upper_pts = [
            P(cx - side * (rx * 1.08), cy - 0.002),
            P(cx - side * (rx * 0.55), cy + ry * 1.04),
            P(cx + side * (rx * 0.15), cy + ry * 1.12),
            P(cx + side * (rx * 0.85), cy + ry * 0.75),
            P(cx + side * (rx * 1.16), cy + ry * 0.18),
            P(cx + side * (rx * 1.02), cy + ry * 0.02),
            P(cx + side * (rx * 0.70), cy + ry * 0.52),
            P(cx + side * (rx * 0.12), cy + ry * 0.80),
            P(cx - side * (rx * 0.52), cy + ry * 0.72),
            P(cx - side * (rx * 0.96), cy - 0.006),
        ]
        draw.polygon(upper_pts, fill=(32, 22, 24, 255))

        # Nep mi mat tren (double eyelid crease)
        crease_pts = [
            P(cx - side * (rx * 0.82), cy + ry * 0.98),
            P(cx, cy + ry * 1.38),
            P(cx + side * (rx * 0.88), cy + ry * 1.08),
        ]
        draw.line(crease_pts, fill=(138, 92, 82, 185), width=max(2, size // 340))

        # Mi duoi mong thanh manh
        lower_pts = [
            P(cx - side * (rx * 0.72), cy - ry * 0.82),
            P(cx, cy - ry * 0.98),
            P(cx + side * (rx * 0.78), cy - ry * 0.75),
        ]
        draw.line(lower_pts, fill=(112, 74, 68, 175), width=max(2, size // 320))

    # 3. Mui anime thanh manh (chi 1 net bong chot mui nhe)
    draw.polygon([P(0.494, 0.448), P(0.506, 0.448), P(0.500, 0.440)], fill=(176, 120, 102, 165))
    draw.ellipse([P(0.486, 0.444), P(0.493, 0.439)], fill=(145, 92, 78, 130))
    draw.ellipse([P(0.507, 0.444), P(0.514, 0.439)], fill=(145, 92, 78, 130))

    # 4. Mieng cuoi hien hoa dac trung cua Xuan Linh (khoe mieng nhech nhe than thien)
    # Moi tren & moi duoi hong tu nhien
    draw.polygon(
        [P(0.446, 0.376), P(0.482, 0.382), P(0.500, 0.378), P(0.518, 0.382), P(0.554, 0.376), P(0.500, 0.369)],
        fill=(218, 146, 136, 140),
    )
    draw.ellipse([P(0.464, 0.371), P(0.536, 0.354)], fill=(224, 152, 140, 125))
    # Duong mieng cuoi thanh manh sac net
    mouth_pts = [
        P(0.438, 0.380),
        P(0.468, 0.371),
        P(0.500, 0.370),
        P(0.532, 0.371),
        P(0.562, 0.380),
    ]
    draw.line(mouth_pts, fill=(115, 62, 58, 235), width=max(3, size // 260))
    # Bong nhe duoi moi duoi
    draw.line([P(0.484, 0.351), P(0.516, 0.351)], fill=(182, 126, 112, 145), width=max(2, size // 360))

    # 5. NOT RUOI DAC TRUNG duoi khoe mieng phai cua Xuan Linh (ben phai tren anh chinh dien, u ~ 0.565, v ~ 0.342)
    draw.ellipse([P(0.561, 0.346), P(0.571, 0.336)], fill=(64, 42, 36, 235))

    # Lam mem nhe bien de khong bi rang cua
    img = img.filter(ImageFilter.SMOOTH)
    img.save(out_path)
    return out_path


def make_cloth_texture(out_path, base_rgb, seam_rgb, size=512, is_polo=True):
    """Ve texture vai sach kieu Genshin (co gradient tren-duoi + duong chi may thanh manh)."""
    arr = np.zeros((size, size, 3), dtype=np.float32)
    yy = np.linspace(0, 1, size)[:, None]
    grad = 1.06 - 0.14 * yy  # Sang hon o vai/nguc, dam hon o gau
    for c in range(3):
        arr[..., c] = base_rgb[c] * grad

    # Van det rat nhe (khong bi nhieu)
    rng = np.random.default_rng(12)
    weave = rng.uniform(-3.0, 3.0, (size, size, 1))
    arr = np.clip(arr + weave, 0, 255).astype(np.uint8)
    img = Image.fromarray(arr, "RGB")
    draw = ImageDraw.Draw(img, "RGBA")
    if is_polo:
        # Duong vien gau ao & chi may
        draw.line([(0, size - 14), (size, size - 14)], fill=(*seam_rgb, 150), width=3)
    else:
        # Duong chi quan kaki
        draw.line([(size // 2, 0), (size // 2, size)], fill=(*seam_rgb, 90), width=2)
    img.save(out_path)
    return out_path


def make_hair_texture(out_path, size=512):
    """Texture van toc anime (cac dai soi muot doc theo V + dai sang angel-ring o v ~ 0.62)."""
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    u = xx / size
    v = yy / size
    # Van soi doc theo U
    strands = 0.5 + 0.5 * np.sin(u * 140.0 + np.sin(u * 35.0) * 1.5) * 0.6 + 0.25 * np.sin(u * 290.0)
    # Mau den xanh than tu nhien (kieu nhan vat nam Genshin: khong den xi 0,0,0 ma co sac xanh tim nhe)
    base = np.zeros((size, size, 3), dtype=np.float32)
    base[..., 0] = 28 + 18 * strands
    base[..., 1] = 30 + 20 * strands
    base[..., 2] = 42 + 26 * strands

    # Gradient goc toc dam hon, ngon toc sang nhe
    v_grad = 0.82 + 0.28 * v
    base *= v_grad[..., None]

    # Angel-ring specular band (dac trung Genshin!)
    ring = np.exp(-((v - 0.38 + 0.04 * np.sin(u * 40.0)) / 0.055) ** 2) * (0.45 + 0.55 * strands)
    base[..., 0] += 55 * ring
    base[..., 1] += 62 * ring
    base[..., 2] += 88 * ring

    Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB").save(out_path)
    return out_path


def generate_all(tex_dir):
    os.makedirs(tex_dir, exist_ok=True)
    return {
        "face": make_face_texture(os.path.join(tex_dir, "face_genshin.png")),
        "polo": make_cloth_texture(os.path.join(tex_dir, "polo_genshin.png"), (34, 46, 76), (20, 28, 48), is_polo=True),
        "pants": make_cloth_texture(os.path.join(tex_dir, "pants_genshin.png"), (214, 198, 172), (170, 152, 128), is_polo=False),
        "hair": make_hair_texture(os.path.join(tex_dir, "hair_genshin.png")),
    }


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    print(generate_all(out))
