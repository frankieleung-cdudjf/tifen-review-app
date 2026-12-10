#!/usr/bin/env python3
"""v8E 启动开屏：生成 StudyBot 品牌开屏图（自有品牌元素，不用酷狗 Logo）。
底色 #16386B（与 App 内开屏遮罩、WebView 背景、theme-color 同色，过渡无缝）；
中央为圆角渐变方块 + 白色 S 字母标 + StudyBot 字标 + 中文副标题。
产物：
 - android/app/src/main/res/drawable*/splash.png（全屏，各密度原尺寸覆盖）
 - android/app/src/main/res/drawable/splash_icon.png（透明底 Logo，供 Android 12+ animatedIcon）
 - ios/App/App/Assets.xcassets/Splash.imageset/splash-2732x2732*.png（2732x2732）
"""
import os
from PIL import Image, ImageDraw, ImageFont

APP = "/home/hatch/workspace/goals/xinjiang-gaokao-physics-tutoring/app"
BG_TOP = (30, 74, 138)    # #1E4A8A
BG_BOT = (12, 37, 71)     # #0C2547
BG_SOLID = (22, 56, 107)  # #16386B
MARK_TOP = (47, 111, 237)  # #2F6FED
MARK_BOT = (124, 92, 255)  # #7C5CFF
WHITE = (255, 255, 255)
DEJAVU_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
NOTO = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"


def font(path, size, index=0):
    try:
        return ImageFont.truetype(path, size, index=index)
    except Exception:
        return ImageFont.load_default()


def gradient_bg(w, h):
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(1, h - 1)
        c = tuple(int(BG_TOP[i] + (BG_BOT[i] - BG_TOP[i]) * t) for i in range(3))
        d.line([(0, y), (w, y)], fill=c)
    return img


def rounded_mask(size, radius):
    from PIL import Image as I
    m = I.new("L", (size, size), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=radius, fill=255)
    return m


def draw_mark(base, cx, cy, size):
    """在 base 上以 (cx, cy) 为中心画圆角渐变方块 + 白色 S。返回 mark 底部 y。"""
    mark = Image.new("RGB", (size, size))
    md = ImageDraw.Draw(mark)
    for y in range(size):
        t = y / max(1, size - 1)
        c = tuple(int(MARK_TOP[i] + (MARK_BOT[i] - MARK_TOP[i]) * t) for i in range(3))
        md.line([(0, y), (size, y)], fill=c)
    mask = rounded_mask(size, int(size * 0.24))
    base.paste(mark, (cx - size // 2, cy - size // 2), mask)
    d = ImageDraw.Draw(base)
    f = font(DEJAVU_B, int(size * 0.62))
    d.text((cx, cy), "S", font=f, fill=WHITE, anchor="mm")
    return cy + size // 2


def draw_full(w, h, path):
    img = gradient_bg(w, h)
    d = ImageDraw.Draw(img)
    m = min(w, h)
    mark = int(m * 0.20)
    cx, cy = w // 2, int(h * 0.44)
    bottom = draw_mark(img, cx, cy, mark)
    f_name = font(DEJAVU_B, int(m * 0.072))
    y_name = bottom + int(m * 0.055)
    d.text((cx, y_name), "StudyBot", font=f_name, fill=WHITE, anchor="ma")
    f_sub = font(NOTO, int(m * 0.030), index=3)
    y_sub = y_name + int(m * 0.075)
    d.text((cx, y_sub), "高中理科核心提分复习系统", font=f_sub, fill=(255, 255, 255), anchor="ma")
    img.save(path)
    return path


def draw_icon(path):
    s = 512
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    mark = int(s * 0.42)
    # 在透明底上画 mark：用 RGBA 渐变
    mimg = Image.new("RGBA", (mark, mark), (0, 0, 0, 0))
    md = ImageDraw.Draw(mimg)
    for y in range(mark):
        t = y / max(1, mark - 1)
        c = tuple(int(MARK_TOP[i] + (MARK_BOT[i] - MARK_TOP[i]) * t) for i in range(3)) + (255,)
        md.line([(0, y), (mark, y)], fill=c)
    mask = rounded_mask(mark, int(mark * 0.24))
    mimg.putalpha(mask)
    cx = s // 2
    img.paste(mimg, (cx - mark // 2, int(s * 0.16)), mimg)
    d = ImageDraw.Draw(img)
    f = font(DEJAVU_B, int(s * 0.13))
    d.text((cx, int(s * 0.16) + mark // 2), "S", font=f, fill=WHITE, anchor="mm")
    f2 = font(DEJAVU_B, int(s * 0.085))
    d.text((cx, int(s * 0.72)), "StudyBot", font=f2, fill=WHITE, anchor="ma")
    img.save(path)
    return path


def main():
    import glob
    made = []
    for p in sorted(glob.glob(os.path.join(APP, "android/app/src/main/res/drawable*/splash.png"))):
        im = Image.open(p)
        made.append(draw_full(im.size[0], im.size[1], p))
    made.append(draw_icon(os.path.join(APP, "android/app/src/main/res/drawable/splash_icon.png")))
    for p in sorted(glob.glob(os.path.join(APP, "ios/App/App/Assets.xcassets/Splash.imageset/*.png"))):
        made.append(draw_full(2732, 2732, p))
    print("generated", len(made), "files")
    for p in made:
        print(" ", p, Image.open(p).size)


if __name__ == "__main__":
    main()
