"""Cửa sổ, cửa sau, ống nước gắn nổi lên tường sau đã đặc, để lưng nhà không trống trơn như hộp. Rất ít mặt, không dùng số ngẫu nhiên nên không đổi phần còn lại của mẫu.

(x, y, z): z là mặt ngoài của tường, mặc định quay về -z. Mọi hàm nhận tên chất liệu để dùng lại đúng chất mẫu đã có."""
from nhe import *

LUNG = math.pi


def _khoi(k, c, x, y, z, w, h, d):  # hộp phẳng 5 mặt, không vát
    hop_nhe(k, c, x, y, z, w, h, d, tren=(1, 1), day=True)


def so_sau(k, x, y, z, w, h, kieu="kinh", c="#6a4c36", chat="go-tron", canh="#3f5a50", ry=LUNG, nguong="#a39c8e", kinh="kinh"):
    """Cửa sổ, (x, y) là tâm. kinh: chất liệu mặt kính, đổi khi mẫu đã đủ số chất liệu. kieu: kinh (hai cánh kính), van (hai cánh ván khép), song (chấn song gỗ trên nền tối)."""
    with k.tai(x, y, z, ry=ry), k.chat(chat):
        for s in (1, -1):
            _khoi(k, c, s * (w / 2 + .02), 0, .02, .09, h + .13, .1)
            _khoi(k, c, 0, s * (h / 2 + .02), .015, w, .09, .09)
        _khoi(k, nguong, 0, -h / 2 - .09, .05, w + .3, .07, .2)
        if kieu == "van":
            for s in (1, -1):
                _khoi(k, canh, s * w / 4, 0, .015, w / 2 - .012, h - .06, .05)
                for u in (-.3, .3):
                    _khoi(k, canh, s * w / 4, u * h, .045, w / 2 - .06, .08, .03)
        else:
            with k.chat(kinh if kieu == "kinh" else chat):
                tam(k, "#33434a" if kieu == "kinh" else "#17130f", 0, 0, .012, w, h)
            if kieu == "kinh":
                _khoi(k, c, 0, 0, .02, .06, h, .05)
                _khoi(k, c, 0, h * .18, .018, w, .045, .04)
            else:
                n = max(4, round(w / .16))
                for i in range(1, n):
                    _khoi(k, c, (i / n - .5) * w, 0, .035, .035, h, .035)


def cua_sau(k, x, y, z, w, h, c="#6a4c36", chat="go-tron", canh="#5c4634", ry=LUNG, so_canh=1, bac="#a39c8e"):
    """Cửa sau khép, (x, y) là giữa mép dưới. bac: màu bậc bước chân, None thì không có."""
    with k.tai(x, y, z, ry=ry), k.chat(chat):
        for s in (1, -1):
            _khoi(k, c, s * (w / 2 + .03), h / 2, .02, .1, h, .12)
        _khoi(k, c, 0, h + .04, .02, w + .16, .1, .12)
        b = w / so_canh
        for i in range(so_canh):
            u = (i + .5) * b - w / 2
            _khoi(k, canh, u, h / 2, .015, b - .015, h - .02, .05)
            for v in (.14, .52, .9):
                _khoi(k, canh, u, h * v, .045, b - .08, .11, .03)
            _khoi(k, "#2b2a28", u + (b / 2 - .12) * (1 if i == 0 else -1), h * .46, .06, .03, .14, .05)
        if bac:
            _khoi(k, bac, 0, .04, .2, w + .3, .1, .4)


def ong_sau(k, x, z, y0, y1, c="#8f9190", chat="kim-loai", r=.045):
    """Ống thoát nước mưa chạy dọc tường, có đai."""
    with k.chat(chat):
        k.ong(c, [(x, y0, z - .2), (x, y0 + .12, z - .08), (x, y1, z - .08)], r, 6)
        with k.chi("gan"):
            for y in np.arange(y0 + .8, y1, 1.5):
                _khoi(k, c, x, y, z - .05, r * 3.2, .04, .14)
