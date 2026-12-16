"""16:4 네컷: 4칸을 가로로 나란히, 각 칸은 위 동물 / 아래 우리 사진."""
import sys
from PIL import Image, ImageOps
U = "/root/.claude/uploads/a38b5788-989f-5a91-b003-7814f37b6410/"
cuts = [("1", U+"edd7e985-image.jpg", True), ("2", U+"dfcd2359-image.jpg", False),
        ("4", U+"bfa19e8e-image.jpg", True), ("5", U+"589e22ec-image.jpg", True)]
W, HH, G = 1440, 720, 40            # 칸 너비, 반쪽 높이(2:1), 간격
CW = 4 * W + 5 * G                  # 전체 너비
CH = CW // 4                        # 16:4 = 4:1
canvas = Image.new("RGB", (CW, CH), "white")
y0 = (CH - 2 * HH) // 2
for i, (n, photo, flip) in enumerate(cuts):
    a = Image.open(f"animals/animal_{n}.png").convert("RGB")
    if flip: a = ImageOps.mirror(a)
    a = ImageOps.fit(a, (W, HH), Image.LANCZOS, centering=(0.5, 0.45))
    p = ImageOps.fit(ImageOps.exif_transpose(Image.open(photo)).convert("RGB"),
                     (W, HH), Image.LANCZOS, centering=(0.5, 0.5))
    x = G + i * (W + G)
    canvas.paste(a, (x, y0)); canvas.paste(p, (x, y0 + HH))
out = sys.argv[1] if len(sys.argv) > 1 else "results/네컷_16x4.jpg"
canvas.save(out, quality=95); print(out, canvas.size)
