#!/usr/bin/env python3
"""
生成 favicon：favicon.svg（手写）+ 以下 PNG/ICO（Pillow 绘制）。

产物（都输出到 assets/，因为 Worker 只透传 /assets/ 下的静态文件）：
  · assets/favicon.ico           16/32/48 —— 最兼容的 ICO
  · assets/apple-touch-icon.png  180x180  —— iOS 添加到主屏

设计：靛紫渐变圆角方块 + 白色立方体标记，与 assets/favicon.svg 一致。
"""
from PIL import Image, ImageDraw

TOP = (99, 102, 241)      # #6366f1
BOTTOM = (139, 92, 246)   # #8b5cf6
WHITE = (255, 255, 255, 255)


def make_icon(size):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    # 垂直渐变
    for y in range(size):
        t = y / (size - 1)
        r = int(TOP[0] + (BOTTOM[0] - TOP[0]) * t)
        g = int(TOP[1] + (BOTTOM[1] - TOP[1]) * t)
        b = int(TOP[2] + (BOTTOM[2] - TOP[2]) * t)
        d.line([(0, y), (size, y)], fill=(r, g, b, 255))

    # 圆角遮罩
    mask = Image.new('L', (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, size, size], radius=int(size * 0.22), fill=255
    )
    img.putalpha(mask)

    # 立方体标记（24 单位空间等比缩放）
    s = size / 24.0
    pt = lambda u, v: (u * s, v * s)  # noqa: E731
    w = max(2, int(size * 0.055))

    hexagon = [pt(12, 2.5), pt(21, 7), pt(21, 17), pt(12, 21.5), pt(3, 17), pt(3, 7)]
    d.line(hexagon + [hexagon[0]], fill=WHITE, width=w, joint='curve')
    d.line([pt(12, 2.5), pt(12, 21.5)], fill=WHITE, width=w)
    d.line([pt(3, 7), pt(12, 11.5), pt(21, 7)], fill=WHITE, width=w, joint='curve')

    return img


if __name__ == '__main__':
    make_icon(180).save('assets/apple-touch-icon.png')

    # ICO：用 256px 原图，让 Pillow 按多尺寸缩放打包
    make_icon(256).save('assets/favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])

    print('wrote assets/favicon.ico / assets/apple-touch-icon.png')
