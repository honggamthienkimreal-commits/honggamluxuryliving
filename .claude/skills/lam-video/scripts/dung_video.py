#!/usr/bin/env python3
"""Dựng video Hồng Gấm Luxury Living từ kịch bản JSON.

  python3 dung_video.py kich-ban.json            dựng video đầy đủ
  python3 dung_video.py kich-ban.json --xem-truoc  chỉ xuất bảng ảnh từng cảnh để duyệt nhanh

Cần: ffmpeg, ffprobe, Pillow. Cách viết JSON: references/cau-truc-json.md
"""
import argparse, json, re, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

SKILL = Path(__file__).resolve().parent.parent
GOC = SKILL.parents[2]  # gốc repo website
NEN, KEM, TRANG, VANG = (11, 11, 11), (236, 228, 214), (255, 250, 240), (196, 164, 124)
FPS, CHUYEN = 30, 0.5
NHAN_WEB = r"Phối cảnh tham khảo|Phối cảnh|Ảnh thực tế|Ảnh từ trên cao|Mặt bằng gợi ý|Mặt bằng"

# text_day: mép dưới khối chữ (không phụ đề / có phụ đề); sub: tâm phụ đề; cua: chiều cao cửa sổ ảnh
KHUNG = {
    "doc":   dict(w=1080, h=1920, x=80, rong=860, day=(1530, 1400), sub=1490, cua=1130, tren=170, chu=104, cao=400),
    "feed":  dict(w=1080, h=1350, x=80, rong=920, day=(1270, 1130), sub=1230, cua=820, tren=70, chu=92, cao=340),
    "ngang": dict(w=1920, h=1080, x=120, rong=1200, day=(970, 850), sub=965, cua=1080, tren=70, chu=100, cao=360),
}


def loi(msg):
    sys.exit("LỖI: " + msg)


def font(ten, co):
    if ten == "serif":
        f = ImageFont.truetype(str(SKILL / "assets/fonts/CormorantGaramond.ttf"), co)
        f.set_variation_by_axes([600])
        return f
    return ImageFont.truetype(str(SKILL / f"assets/fonts/BeVietnamPro-{ten}.ttf"), co)


def tim_tep(p, goc_json):
    for g in (Path("/"), goc_json, GOC, Path.cwd()):
        q = g / p
        if q.is_file():
            return q
    loi(f"không tìm thấy tệp {p}")


def do_dai(tep):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(tep)],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        loi(f"không đọc được thời lượng của {tep}: {r.stderr.strip()}")


def co_tieng(tep):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0",
                        str(tep)], capture_output=True, text=True)
    return bool(r.stdout.strip())


def chu_thich_web():
    """Nhãn ảnh lấy từ chú thích trên website: tên tệp -> 'Phối cảnh', 'Ảnh thực tế'..."""
    kq = {}
    for f in GOC.glob("*.html"):
        for the in re.findall(r"<img\b[^>]*>", f.read_text(encoding="utf-8")):
            s, a = re.search(r'src="([^"]+)"', the), re.search(r'alt="([^"]*)"', the)
            if s and a and re.match(NHAN_WEB, a[1]):
                kq.setdefault(Path(s[1]).name, re.match(NHAN_WEB, a[1])[0])
    return kq


# ---------- chữ ----------
def dinh(s):
    """Giữ số và đơn vị trên cùng một dòng."""
    return re.sub(r"(\d) (m²|m\b|căn\b|tầng\b|phút\b|triệu\b|tỷ\b|PN\b|năm\b|tháng\b)", "\\1\u00a0\\2", s)


def tach_tu(s):
    """'Trần cao *6,5 m*' -> [(chữ, có nhấn vàng, dính liền chữ trước)]"""
    kq, cach = [], True
    for i, doan in enumerate(dinh(s).split("*")):
        for m in re.finditer(r"[ \n]+|[^ \n]+", doan):
            if m[0].isspace() and "\u00a0" not in m[0]:
                cach = True
            else:
                kq.append((m[0], i % 2 == 1, not cach))
                cach = False
    return kq


def ngat_dong(tu, f, rong):
    cach, dong, cur, w = f.getlength(" "), [], [], 0
    for t, n, noi in tu:
        lw = f.getlength(t)
        them = lw + (0 if noi or not cur else cach)
        if cur and w + them > rong and not noi:
            dong.append((cur, w))
            cur, w, them = [], 0, lw
        cur.append((t, n, w + them - lw))
        w += them
    if cur:
        dong.append((cur, w))
    return dong


def ngat_can(tu, f, rong):
    """Ngắt dòng cân: thu hẹp bề rộng tới mức nhỏ nhất vẫn giữ số dòng, tránh dòng cuối lẻ một chữ."""
    tot = ngat_dong(tu, f, rong)
    n = len(tot)
    if n < 2:
        return tot
    r = rong
    while r > rong * 0.5:
        r -= 20
        d = ngat_dong(tu, f, r)
        if len(d) != n or max(w for _, w in d) > rong:
            break
        tot = d
    return tot


def ve_gian(d, xy, s, f, mau, gian):
    x, y = xy
    for c in s:
        d.text((x, y), c, font=f, fill=mau)
        x += f.getlength(c) + gian
    return x - gian


def rong_gian(s, f, gian):
    return sum(f.getlength(c) + gian for c in s) - gian


def khoi_chu(K, c, co_sub):
    """Lớp chữ của một cảnh, trong suốt, cỡ cả khung."""
    lop = Image.new("RGBA", (K["w"], K["h"]), (0, 0, 0, 0))
    d = ImageDraw.Draw(lop)
    nho, chu, phu = c.get("nho", ""), c.get("chu", ""), c.get("phu", "")
    fn, fp = font("SemiBold", 28), font("Regular", 38)
    dp = ngat_can(tach_tu(phu), fp, K["rong"]) if phu else []
    co = K["chu"]
    while True:
        fc = font("serif", co)
        dc = ngat_can(tach_tu(chu), fc, K["rong"]) if chu else []
        cao = (56 if nho else 0) + int(len(dc) * co * 1.06) + (18 + len(dp) * 54 if dp else 0)
        vua = cao <= K["cao"] and all(w <= K["rong"] for _, w in dc)
        if vua or co <= 56:
            break
        co -= 4
    if not vua or len(dp) > 2:
        print(f"  CẢNH BÁO: chữ quá dài, nên rút gọn: {chu!r} / {phu!r}")
    y = K["day"][1 if co_sub else 0] - cao
    if nho:
        s = nho.upper()
        ve_gian(d, (K["x"], y), s, fn, VANG + (255,), 5 if rong_gian(s, fn, 5) <= K["rong"] else 1)
        y += 56
    for dong, _ in dc:
        for t, n, x in dong:
            d.text((K["x"] + x, y), t, font=fc, fill=(VANG if n else TRANG) + (255,))
        y += int(co * 1.06)
    y += 18
    for dong, _ in dp:
        for t, n, x in dong:
            d.text((K["x"] + x, y), t, font=fp, fill=(VANG if n else KEM) + (255,))
        y += 54
    return lop


def lop_tren(K, nhan):
    """Nhãn ảnh bên trái, tên thương hiệu bên phải; đứng yên suốt cảnh."""
    lop = Image.new("RGBA", (K["w"], K["h"]), (0, 0, 0, 0))
    d = ImageDraw.Draw(lop)
    y = K["tren"]
    if nhan:
        f = font("Medium", 26)
        w = f.getlength(nhan)
        d.rounded_rectangle((K["x"], y - 8, K["x"] + w + 36, y + 42), 25, fill=(11, 11, 11, 165))
        d.text((K["x"] + 18, y), nhan, font=f, fill=KEM + (255,))
    f, s = font("serif", 34), "HỒNG GẤM"
    ve_gian(d, (K["w"] - K["x"] - rong_gian(s, f, 7), y - 5), s, f, TRANG + (235,), 7)
    bong = Image.new("RGBA", lop.size, (0, 0, 0, 0))
    bong.putalpha(lop.getchannel("A").filter(ImageFilter.GaussianBlur(9)).point(lambda a: min(255, int(a * .8))))
    return Image.alpha_composite(bong, lop)


def lop_ket(K, c):
    lop = Image.new("RGBA", (K["w"], K["h"]), NEN + (255,))
    d = ImageDraw.Draw(lop)
    giua = K["w"] // 2
    rong = K["w"] - 200
    logo = Image.open(SKILL / "assets/logo-mark.png").convert("RGBA").resize((240, 240), Image.LANCZOS)
    fc, fp = font("serif", 64), font("Regular", 36)
    dc = ngat_can(tach_tu(c.get("chu", "Chọn đúng căn, hiểu rõ giá, *an tâm quyết định.*")), fc, rong)
    phu = c.get("phu", "")
    dp = ngat_can(tach_tu(phu), fp, rong) if phu else []
    cao = 240 + 50 + 90 + 60 + 70 + len(dc) * 72 + (20 + len(dp) * 50 if dp else 0) + 60 + 90 + 60
    y = (K["h"] - cao) // 2 - (60 if K["h"] == 1920 else 0)
    lop.paste(logo, (giua - 120, y), logo)
    y += 290
    f, s = font("serif", 76), "HỒNG GẤM"
    ve_gian(d, (giua - rong_gian(s, f, 16) / 2, y), s, f, TRANG, 16)
    y += 96
    f, s = font("Regular", 26), "LUXURY LIVING"
    ve_gian(d, (giua - rong_gian(s, f, 11) / 2, y), s, f, VANG, 11)
    y += 114
    for dong_ds, ff, b, mau in ((dc, fc, 72, TRANG), (dp, fp, 50, KEM)):
        for dong, w in dong_ds:
            for t, n, x in dong:
                d.text((giua - w / 2 + x, y), t, font=ff, fill=VANG if n else mau)
            y += b
        y += 20 if dong_ds is dc and dp else 0
    y += 60
    f, s = font("SemiBold", 42), c.get("lien_he", "Gọi / Zalo 0935 082 086")
    w = f.getlength(s)
    d.rounded_rectangle((giua - w / 2 - 48, y, giua + w / 2 + 48, y + 90), 45, fill=VANG)
    d.text((giua, y + 45), s, font=f, fill=(17, 17, 17), anchor="mm")
    d.text((giua, y + 135), "honggamluxuryliving.vn", font=font("Regular", 32), fill=KEM, anchor="mm")
    return lop


# ---------- hình ----------
def em_diu(p):
    return p * p * (3 - 2 * p)


def doc_chuyen(w, h, y0, y1, a0, a1):
    """Mặt nạ chuyển dọc: a0 trên y0, a1 dưới y1."""
    cot = Image.new("L", (1, h))
    cot.putdata([int(a0 + (a1 - a0) * em_diu(min(1, max(0, (y - y0) / (y1 - y0))))) for y in range(h)])
    return cot.resize((w, h))


class Hinh:
    """Ảnh tĩnh có chuyển động chậm. Cắt bằng tọa độ thực nên không bị giật từng điểm ảnh."""

    def __init__(self, K, c, tep, dai, thu_tu):
        self.K, self.dai = K, dai
        im = ImageOps.exif_transpose(Image.open(tep)).convert("RGB")
        ngang = im.width / im.height
        self.bc = c.get("bo_cuc") or ("tran" if K["w"] > K["h"] or ngang < 0.9 else "khung")
        if self.bc not in ("tran", "khung", "vua"):
            loi(f"bo_cuc {self.bc!r} không hợp lệ (tran, khung, vua)")
        self.cua = (K["w"], K["h"] if self.bc == "tran" else K["cua"])
        if self.bc == "vua":  # mặt bằng: thấy trọn bản vẽ, không cắt
            le = 40
            top = K["tren"] + 70
            ngang = K["w"] > K["h"]  # khung ngang: chữ bên trái, bản vẽ bên phải
            trai = K["x"] + 660 if ngang else le
            o = (K["w"] - trai - le, (K["h"] - 190 if ngang else K["cua"] - 40) - top)
            nho = ImageOps.contain(im, o, Image.LANCZOS)
            self.nen = Image.new("RGB", (K["w"], K["h"]), NEN)
            self.nen.paste(nho, (trai + (o[0] - nho.width) // 2, top + (o[1] - nho.height) // 2))
            return
        cw, ch = self.cua
        ti = max(cw / im.width, ch / im.height)
        if ti > 2.2:
            print(f"  CẢNH BÁO: {Path(tep).name} phải phóng {ti:.1f} lần, hình sẽ mờ; thử bo_cuc khung")
        # thu ảnh quá lớn về vừa đủ để dựng nhanh
        if ti < 0.75:
            im = im.resize((round(im.width * ti * 1.3), round(im.height * ti * 1.3)), Image.LANCZOS)
            ti = max(cw / im.width, ch / im.height)
        self.im, self.ow, self.oh = im, cw / ti, ch / ti
        du_ngang = im.width / self.ow
        self.cd = c.get("chuyen_dong") or (("phai", "trai")[thu_tu % 2] if du_ngang > 1.25 else ("vao", "ra")[thu_tu % 2])
        if self.cd not in ("vao", "ra", "trai", "phai"):
            loi(f"chuyen_dong {self.cd!r} không hợp lệ (vao, ra, trai, phai)")
        self.tam = c.get("tam", [0.5, 0.5])

    def khung(self, t):
        if self.bc == "vua":
            return self.nen.copy()
        p = min(1, t / (self.dai + CHUYEN))
        tx, ty = self.tam
        if self.cd in ("vao", "ra"):
            z = 1 + 0.09 * (p if self.cd == "vao" else 1 - p)
        else:
            z = 1.03
            # lia tối đa 22% bề ngang ảnh quanh tâm để không nhanh gây chóng mặt
            q = (p - 0.5) * 0.22 * (1 if self.cd == "phai" else -1)
            tx = tx + q
        w, h = self.ow / z, self.oh / z
        # tam là điểm cần nằm giữa khung; chặn lại ở mép ảnh
        nua_x, nua_y = w / 2, h / 2
        if self.cd in ("trai", "phai"):
            # dời cả hành trình vào trong ảnh để chuyển động không khựng ở mép
            bien = 0.11 * self.im.width
            thieu = nua_x + bien - self.im.width / 2
            if thieu > 0:
                bien = max(0, bien - thieu)
            g = min(max(self.tam[0] * self.im.width, nua_x + bien), self.im.width - nua_x - bien)
            cx = g + (p - 0.5) * 2 * bien * (1 if self.cd == "phai" else -1)
        else:
            cx = min(max(tx * self.im.width, nua_x), self.im.width - nua_x)
        cy = min(max(ty * self.im.height, nua_y), self.im.height - nua_y)
        o = (max(0, cx - nua_x), max(0, cy - nua_y), min(self.im.width, cx + nua_x), min(self.im.height, cy + nua_y))
        return self.im.resize(self.cua, Image.BICUBIC, box=o)


class Phim:
    """Clip quay thật: phủ kín khung, hết clip thì giữ hình cuối."""

    def __init__(self, K, c, tep, dai, thu_tu):
        self.bc, self.cua = "tran", (K["w"], K["h"])
        self.n = K["w"] * K["h"] * 3
        self.cuoi = None
        tx, ty = c.get("tam", [0.5, 0.5])
        loc = (f"fps={FPS},scale={K['w']}:{K['h']}:force_original_aspect_ratio=increase,"
               f"crop={K['w']}:{K['h']}:(iw-ow)*{tx}:(ih-oh)*{ty}")
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(c.get("tu", 0)), "-i", str(tep), "-t", str(dai + CHUYEN),
                                   "-an", "-vf", loc, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)

    def khung(self, t):
        b = self.p.stdout.read(self.n)
        if len(b) == self.n:
            self.cuoi = Image.frombytes("RGB", self.cua, b)
        if self.cuoi is None:
            loi("không đọc được hình từ clip (kiểm tra mốc 'tu' có vượt quá độ dài clip)")
        return self.cuoi.copy()

    def dong(self):
        self.p.stdout.close()
        self.p.kill()
        self.p.wait()


class Canh:
    def __init__(self, K, c, i, co_sub):
        self.K, self.c, self.dai = K, c, c["_dai"]
        self.ket = lop_ket(K, c).convert("RGB") if c.get("ket") else None
        if self.ket:
            return
        W, H = K["w"], K["h"]
        self.nguon = (Phim if "video" in c else Hinh)(K, c, c["_tep"], self.dai, i)
        Kc = dict(K, rong=600) if self.nguon.bc == "vua" and W > H else K
        self.chu = khoi_chu(Kc, c, co_sub) if any(c.get(k) for k in ("nho", "chu", "phu")) else None
        self.tren = lop_tren(K, c.get("nhan", ""))
        if self.nguon.bc == "khung":
            self.mat_na = doc_chuyen(W, self.nguon.cua[1], self.nguon.cua[1] - 260, self.nguon.cua[1], 255, 0)
        elif self.nguon.bc == "tran" and (self.chu or co_sub):
            self.toi = doc_chuyen(W, H, H * .36, H * .66, 0, 215)
        else:
            self.toi = None
        self.toi_tren = doc_chuyen(W, K["tren"] + 160, 0, K["tren"] + 160, 150, 0) if self.nguon.bc != "vua" else None
        if self.chu:
            self.o = self.chu.getbbox()
            self.chu = self.chu.crop(self.o)
            self.a = self.chu.getchannel("A")
            self.chu = self.chu.convert("RGB")

    def khung(self, t):
        if self.ket:
            return self.ket.copy()
        im = self.nguon.khung(t)
        if self.nguon.bc == "khung":
            nen = Image.new("RGB", (self.K["w"], self.K["h"]), NEN)
            nen.paste(im, (0, 0), self.mat_na)
            im = nen
        elif self.nguon.bc == "tran" and self.toi:
            im.paste(NEN, (0, 0, im.width, im.height), self.toi)
        if self.toi_tren:
            im.paste(NEN, (0, 0, *self.toi_tren.size), self.toi_tren)
        im.paste(self.tren, (0, 0), self.tren)
        if self.chu:
            p = em_diu(min(1, max(0, (t - 0.25) / 0.6)))
            if p > 0:
                a = self.a if p == 1 else self.a.point(lambda v: int(v * p))
                im.paste(self.chu, (self.o[0], self.o[1] + round(26 * (1 - p))), a)
        return im

    def dong(self):
        if not self.ket and isinstance(self.nguon, Phim):
            self.nguon.dong()


# ---------- phụ đề ----------
def cat_phu_de(K, canh):
    """Cắt lời thành cụm tối đa 2 dòng; chia thời gian theo số tiếng. Trả về [(đầu, cuối, chữ)]."""
    f, rong, kq, t0 = font("Medium", 42), min(K["w"] - 2 * K["x"], 1200) - 60, [], 0
    for c in canh:
        cum = []
        for cau in re.split(r"(?<=[.!?…:;])\s+", c.get("loi", "").strip()):
            tu = dinh(cau).split(" ") if cau else []
            n = 1
            while tu:  # tăng số cụm tới khi cụm nào cũng vừa 2 dòng; chia đều để không lẻ một hai chữ
                chia = [tu[len(tu) * i // n:len(tu) * (i + 1) // n] for i in range(n)]
                if n >= len(tu) or all(len(ngat_dong([(x, False, False) for x in q], f, rong)) <= 2 for q in chia):
                    cum += chia
                    break
                n += 1
        noi = min(c["_dai"], c.get("_noi") or c["_dai"] - 0.3)
        tong, t = sum(map(len, cum)) or 1, t0
        for x in cum:
            d = noi * len(x) / tong
            kq.append((t, t + d, " ".join(x)))
            t += d
        t0 += c["_dai"]
    return kq


def lop_phu_de(K, s):
    f = font("Medium", 42)
    dong = ngat_can([(t, False, False) for t in s.split(" ")], f, min(K["w"] - 2 * K["x"], 1200) - 60)
    lop = Image.new("RGBA", (K["w"], K["h"]), (0, 0, 0, 0))
    d = ImageDraw.Draw(lop)
    r = max(w for _, w in dong) / 2 + 30
    y0 = K["sub"] - len(dong) * 29
    d.rounded_rectangle((K["w"] / 2 - r, y0 - 14, K["w"] / 2 + r, y0 + len(dong) * 58 + 14), 18, fill=(11, 11, 11, 170))
    for i, (ds, w) in enumerate(dong):
        for t, _, x in ds:
            d.text((K["w"] / 2 - w / 2 + x, y0 + i * 58), t, font=f, fill=(255, 255, 255, 255))
    return lop


def moc(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


# ---------- tiếng ----------
def lenh_tieng(kb, canh, tong, goc_json):
    """Trả về (danh sách đầu vào ffmpeg, bộ lọc). Đầu vào 0 là hình."""
    vao, loc, giong, t0 = [], [], [], 0

    def them(*a):
        vao.extend(a)
        return sum(1 for x in vao if x == "-i")

    if kb.get("giong"):
        n = them("-i", str(tim_tep(kb["giong"], goc_json)))
        loc.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo[g{n}]")
        giong.append(f"[g{n}]")
    for c in canh:
        ms = round(t0 * 1000)
        nguon = []
        if c.get("giong"):
            nguon.append(them("-i", str(c["_giong"])))
        if c.get("giu_tieng"):
            if co_tieng(c["_tep"]):
                nguon.append(them("-ss", str(c.get("tu", 0)), "-t", str(c["_dai"]), "-i", str(c["_tep"])))
            else:
                print(f"  CẢNH BÁO: {c['video']} không có tiếng, bỏ qua giu_tieng")
        for n in nguon:
            loc.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}:all=1[g{n}]")
            giong.append(f"[g{n}]")
        t0 += c["_dai"]
    if kb.get("nhac"):
        n = them("-stream_loop", "-1", "-i", str(tim_tep(kb["nhac"], goc_json)))
        muc = kb.get("muc_nhac", 0.15 if giong else 0.8)
        loc.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume={muc},atrim=0:{tong},"
                   f"afade=t=in:d=0.6,afade=t=out:st={max(0, tong - 1.5)}:d=1.5[g{n}]")
        giong.append(f"[g{n}]")
    if giong:
        loc.append(f"{''.join(giong)}amix=inputs={len(giong)}:duration=longest:normalize=0,"
                   f"loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,apad,atrim=0:{tong}[a]")
    else:  # luôn có một đường tiếng, vì vài nền tảng từ chối video không có tiếng
        loc.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{tong}[a]")
    return vao, ";".join(loc), bool(giong)


# ---------- chính ----------
def chuan_bi(kb, goc_json):
    canh = kb.get("canh") or loi("kịch bản chưa có 'canh'")
    alt = chu_thich_web()
    for i, c in enumerate(canh, 1):
        if not c.get("ket"):
            if ("hinh" in c) == ("video" in c):
                loi(f"cảnh {i} cần đúng một trong hai: 'hinh' hoặc 'video'")
            c["_tep"] = tim_tep(c.get("hinh") or c["video"], goc_json)
            goc = alt.get(c["_tep"].name, "") if "hinh" in c else ""
            if "nhan" not in c:
                c["nhan"] = goc
                if "hinh" in c and not goc:
                    print(f"  CẢNH BÁO: cảnh {i} ({c['_tep'].name}) chưa rõ là phối cảnh hay ảnh thực tế; hãy ghi 'nhan'")
            elif goc.startswith("Phối cảnh") and "phối cảnh" not in c["nhan"].lower():
                print(f"  CẢNH BÁO: cảnh {i} là phối cảnh trên website nhưng nhãn đang ghi {c['nhan']!r}")
        if c.get("giong"):
            c["_giong"] = tim_tep(c["giong"], goc_json)
            c["_noi"] = do_dai(c["_giong"])
        doc = len(c.get("loi", "").split()) / 3.3
        if c.get("giay"):
            dai = float(c["giay"])
            if doc > dai and not c.get("giong") and not c.get("giu_tieng"):
                print(f"  CẢNH BÁO: cảnh {i} dài {dai:g}s nhưng lời cần khoảng {doc:.1f}s để đọc")
            if c.get("_noi", 0) > dai:
                print(f"  CẢNH BÁO: cảnh {i} giọng đọc {c['_noi']:.1f}s dài hơn cảnh {dai:g}s, sẽ đè sang cảnh sau")
        elif c.get("_noi"):
            dai = c["_noi"] + 0.4
        else:
            dai = max(3.0, doc + 0.6)
        if "video" in c:
            con = do_dai(c["_tep"]) - c.get("tu", 0)
            if con < dai:
                print(f"  CẢNH BÁO: cảnh {i} clip chỉ còn {con:.1f}s, thiếu so với {dai:.1f}s nên hình cuối sẽ đứng yên")
        c["_dai"] = max(1, round(dai * FPS)) / FPS
    return canh


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kich_ban", type=Path)
    ap.add_argument("--xem-truoc", action="store_true", help="chỉ xuất bảng ảnh từng cảnh")
    ap.add_argument("--khung", choices=KHUNG, help="đổi khung hình so với kịch bản")
    a = ap.parse_args()
    try:
        kb = json.loads(a.kich_ban.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        loi(f"không đọc được kịch bản: {e}")
    goc_json = a.kich_ban.resolve().parent
    loai = a.khung or kb.get("khung", "doc")
    if loai not in KHUNG:
        loi(f"khung {loai!r} không hợp lệ ({', '.join(KHUNG)})")
    K = KHUNG[loai]
    ra = goc_json / f"{kb.get('ten') or a.kich_ban.stem}-{loai}"
    canh = chuan_bi(kb, goc_json)
    tong = sum(c["_dai"] for c in canh)
    co_sub = bool(kb.get("phu_de")) and any(c.get("loi") for c in canh)
    pd = cat_phu_de(K, canh)
    if tong > 90:
        print(f"  CẢNH BÁO: video dài {tong:.0f}s, nên dưới 60s cho video ngắn")

    if a.xem_truoc:
        cao, o, t0 = 640, [], 0
        for i, c in enumerate(canh):
            x = Canh(K, c, i, co_sub)
            t = min(1.2, c["_dai"] / 2)
            im = x.khung(t)
            x.dong()
            if co_sub and not c.get("ket"):
                for s, e, chu in pd:
                    if s <= t0 + t < e:
                        l = lop_phu_de(K, chu)
                        im.paste(l, (0, 0), l)
            o.append(im.resize((round(K["w"] * cao / K["h"]), cao), Image.LANCZOS))
            t0 += c["_dai"]
        cot = min(len(o), 5 if K["w"] < K["h"] else 2)
        w = o[0].width
        bang = Image.new("RGB", (cot * (w + 12) + 12, -(-len(o) // cot) * (cao + 12) + 12), (70, 70, 70))
        for i, im in enumerate(o):
            bang.paste(im, (12 + i % cot * (w + 12), 12 + i // cot * (cao + 12)))
        dich = Path(f"{ra}-xem-truoc.jpg")
        bang.save(dich, quality=88)
        print(f"Xem trước: {dich}  ({len(canh)} cảnh, {tong:.1f}s)")
        return

    vao, loc, tieng = lenh_tieng(kb, canh, tong, goc_json)
    mp4 = Path(f"{ra}.mp4")
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{K['w']}x{K['h']}", "-r", str(FPS), "-i", "-",
         *vao, "-filter_complex", "[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v];" + loc,
         "-map", "[v]", "-map", "[a]", "-t", str(tong), "-c:v", "libx264", "-preset", "medium", "-crf", "19",
         "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
         "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(mp4)], stdin=subprocess.PIPE)
    truoc, n_tong, sub_hien, sub_lop = None, 0, None, None
    try:
        for i, c in enumerate(canh):
            nay = Canh(K, c, i, co_sub)
            n = round(c["_dai"] * FPS)
            for k in range(n):
                t = k / FPS
                im = nay.khung(t)
                if truoc and t < CHUYEN:
                    im = Image.blend(truoc.khung(truoc.dai + t), im, em_diu((t + 1 / FPS) / CHUYEN))
                if n_tong == round(1.2 * FPS):
                    im.save(f"{ra}-bia.jpg", quality=92)
                if co_sub:
                    T = n_tong / FPS
                    # cảnh kết đã đầy chữ nên không in phụ đề đè lên; tệp .srt vẫn có đủ
                    chu = None if c.get("ket") else next((s for b, e, s in pd if b <= T < e), None)
                    if chu != sub_hien:
                        sub_hien, sub_lop = chu, lop_phu_de(K, chu) if chu else None
                    if sub_lop:
                        im.paste(sub_lop, (0, 0), sub_lop)
                ff.stdin.write(im.tobytes())
                n_tong += 1
                if truoc and t >= CHUYEN:
                    truoc.dong()
                    truoc = None
            if truoc:
                truoc.dong()
            truoc = nay
            print(f"  cảnh {i + 1}/{len(canh)} xong", flush=True)
        truoc.dong()
        ff.stdin.close()
    except BrokenPipeError:
        pass
    if ff.wait():
        loi("ffmpeg dừng giữa chừng, xem thông báo phía trên")
    if pd:
        Path(f"{ra}.srt").write_text("\n".join(f"{i}\n{moc(s)} --> {moc(e)}\n{x}\n" for i, (s, e, x) in enumerate(pd, 1)),
                                     encoding="utf-8")
    print(f"Video: {mp4}  ({do_dai(mp4):.1f}s, {K['w']}x{K['h']}, {mp4.stat().st_size / 1e6:.1f} MB)")
    if not tieng:
        print("Video đang KHÔNG có tiếng: thêm nhạc trong TikTok/Facebook, hoặc khai báo 'giong' / 'nhac'.")


if __name__ == "__main__":
    main()
