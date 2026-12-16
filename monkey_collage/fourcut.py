"""인생네컷 스타일 4x6 세로 프레임: 2x2 칸, 각 칸 = 위 동물 / 아래 우리 사진."""
import sys
from PIL import Image, ImageOps, ImageDraw, ImageFont
U = "/root/.claude/uploads/a38b5788-989f-5a91-b003-7814f37b6410/"
cuts = [("1", U+"edd7e985-image.jpg", True), ("2", U+"dfcd2359-image.jpg", False),
        ("4", U+"bfa19e8e-image.jpg", True), ("5", U+"589e22ec-image.jpg", True)]
CW, CH, G, FOOT = 2400, 3600, 60, 300        # 4x6 (2:3), 간격, 아래 글씨 영역
BG, FG = (20, 20, 20), (240, 240, 240)
cw = (CW - 3 * G) // 2
hh = (CH - 3 * G - FOOT) // 4                # 반쪽(동물 or 사람) 높이
canvas = Image.new("RGB", (CW, CH), BG)
for i, (n, photo, flip) in enumerate(cuts):
    a = Image.open(f"animals/animal_{n}.png").convert("RGB")
    if flip: a = ImageOps.mirror(a)
    a = ImageOps.fit(a, (cw, hh), Image.LANCZOS, centering=(0.5, 0.45))
    p = ImageOps.fit(ImageOps.exif_transpose(Image.open(photo)).convert("RGB"),
                     (cw, hh), Image.LANCZOS, centering=(0.5, 0.5))
    x = G + (i % 2) * (cw + G)
    y = G + (i // 2) * (2 * hh + G)
    canvas.paste(a, (x, y)); canvas.paste(p, (x, y + hh))
d = ImageDraw.Draw(canvas)
fy = CH - FOOT
for text, size, dy in [("MONKEY SEE, MONKEY DO", 96, 50), ("2026.12.16", 60, 180)]:
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
    w = d.textlength(text, font=f)
    d.text(((CW - w) / 2, fy + dy), text, font=f, fill=FG)
out = sys.argv[1] if len(sys.argv) > 1 else "results/인생네컷.jpg"
canvas.save(out, quality=95); print(out, canvas.size)
