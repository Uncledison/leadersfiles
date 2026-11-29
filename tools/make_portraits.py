#!/usr/bin/env python3
"""생성한 초상 원본(downloads/*.png)을 사이트 규격 4종으로 변환한다.

    <img>.jpg        900 x 1350
    <img>.webp       900 x 1350
    <img>-thumb.webp 360 x 440
    og-<img>.jpg     1200 x 630

사용: python3 tools/make_portraits.py morita:downloads/morita.png ... [--face=0.33]
"""
import os
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img")


def cover(im, tw, th, focus_y=0.34, focus_x=0.5):
    """비율 유지 크롭으로 tw x th 를 채운다. focus 는 잘라낼 창의 중심(0~1)."""
    w, h = im.size
    target = tw / th
    if w / h > target:  # 원본이 더 넓다 -> 좌우를 자른다
        nw = int(round(h * target))
        nh = h
    else:
        nw = w
        nh = int(round(w / target))
    left = int(round((w - nw) * focus_x))
    top = int(round((h - nh) * focus_y))
    left = max(0, min(w - nw, left))
    top = max(0, min(h - nh, top))
    return im.crop((left, top, left + nw, top + nh)).resize((tw, th), Image.LANCZOS)


def main(argv):
    focus_y = 0.34
    items = []
    for a in argv[1:]:
        if a.startswith("--face="):
            focus_y = float(a.split("=", 1)[1])
        else:
            name, src = a.split(":", 1)
            items.append((name, src))
    for name, src in items:
        im = Image.open(src).convert("RGB")
        big = cover(im, 900, 1350, focus_y)
        big.save(os.path.join(OUT, name + ".jpg"), quality=92, optimize=True)
        big.save(os.path.join(OUT, name + ".webp"), quality=88, method=6)
        thumb = cover(im, 360, 440, focus_y)
        thumb.save(os.path.join(OUT, name + "-thumb.webp"), quality=86, method=6)
        og = cover(im, 1200, 630, min(focus_y, 0.30))
        og.save(os.path.join(OUT, "og-" + name + ".jpg"), quality=90, optimize=True)
        print(name, Image.open(os.path.join(OUT, name + ".jpg")).size,
              Image.open(os.path.join(OUT, name + "-thumb.webp")).size,
              Image.open(os.path.join(OUT, "og-" + name + ".jpg")).size)


if __name__ == "__main__":
    main(sys.argv)
