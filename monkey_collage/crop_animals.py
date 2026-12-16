import cv2, numpy as np, sys
src = "/root/.claude/uploads/a38b5788-989f-5a91-b003-7814f37b6410/"
items = [("db26c31c-image.png",330,"1"),("7cd75eac-image.png",327,"2"),
         ("4cd6c4e5-image.png",327,"4"),("6a4dd629-image.png",327,"5")]
for f, top, n in items:
    img = cv2.imread(src+f)
    crop = img[top+2: top+784].copy()           # animal half only
    mask = np.zeros(crop.shape[:2], np.uint8)   # cover the "n/5" badge
    cv2.rectangle(mask, (1025, 30), (1150, 125), 255, -1)
    crop = cv2.inpaint(crop, mask, 9, cv2.INPAINT_TELEA)
    cv2.imwrite(f"animals/animal_{n}.png", crop)
    print(n, crop.shape)
