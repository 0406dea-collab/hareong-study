"""Usage: python3 combine.py <animal_number> <our_photo> [out.png] [--flip]
동물 사진(위) + 우리 사진(아래)을 같은 크기로 맞춰 세로로 붙임."""
import sys
from PIL import Image, ImageOps
n, photo = sys.argv[1], sys.argv[2]
pos = [a for a in sys.argv[3:] if not a.startswith("--")]
out = pos[0] if pos else f"result_{n}.jpg"
top = Image.open(f"animals/animal_{n}.png").convert("RGB")
if "--flip" in sys.argv:
    top = ImageOps.mirror(top)  # 동물 좌우 반전
W = 1440
top = top.resize((W, round(top.height * W / top.width)), Image.LANCZOS)
H = top.height
ours = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")
# 얼굴이 보통 위쪽에 있으니 세로로는 위쪽 40% 지점 기준으로 잘라 맞춤
bottom = ImageOps.fit(ours, (W, H), Image.LANCZOS, centering=(0.5, 0.4))
canvas = Image.new("RGB", (W, H * 2))
canvas.paste(top, (0, 0)); canvas.paste(bottom, (0, H))
canvas.save(out, quality=95)
print("saved", out)
