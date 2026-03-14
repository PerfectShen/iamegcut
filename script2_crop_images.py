"""
脚本2：读取 data.json，按位置计算裁剪坐标，裁剪图片并输出到 output 文件夹
用法：python3 script2_crop_images.py <图片文件夹路径>

依赖：pip install Pillow
"""

import os
import sys
import json
from PIL import Image

# ============================================================
# 配置区域 — 根据实际情况调整
# ============================================================

CROP_X = 0          # 裁剪起点 X 坐标（固定值，像素）
CROP_WIDTH = 750    # 裁剪宽度（像素）
CROP_HEIGHT = 240   # 裁剪高度（像素）

Y_OFFSET = 456        # y 换算公式中的固定偏移（像素）
Y_ITEM_HEIGHT = 240 # y 换算公式中的固定高度，每个位置对应的高度（像素）

# y = Y_OFFSET + (position - 1) * Y_ITEM_HEIGHT

# ============================================================

def calc_y(position):
    return Y_OFFSET + (position - 1) * Y_ITEM_HEIGHT

def main():
    if len(sys.argv) < 2:
        print("用法: python3 script2_crop_images.py <图片文件夹路径>")
        sys.exit(1)

    folder = sys.argv[1]

    if not os.path.isdir(folder):
        print(f"错误：找不到文件夹 {folder}")
        sys.exit(1)

    json_path = os.path.join(folder, 'data.json')
    if not os.path.exists(json_path):
        print(f"错误：找不到 {json_path}，请先运行脚本1")
        sys.exit(1)

    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # 创建 output 文件夹
    output_dir = os.path.join(folder, 'output')
    os.makedirs(output_dir, exist_ok=True)

    for item in data:
        name = item['name']
        position = item['position']

        img_path = os.path.join(folder, name)
        if not os.path.exists(img_path):
            print(f"警告：找不到图片 {img_path}，跳过")
            continue

        y = calc_y(position)
        left = CROP_X
        upper = y
        right = CROP_X + CROP_WIDTH
        lower = y + CROP_HEIGHT

        img = Image.open(img_path)
        w, h = img.size

        # 边界检查
        if lower > h or right > w:
            print(f"警告：{name} 裁剪区域超出图片边界（图片 {w}x{h}，裁剪 {right}x{lower}），跳过")
            continue

        cropped = img.crop((left, upper, right, lower))
        out_path = os.path.join(output_dir, name)
        cropped.save(out_path)
        print(f"裁剪完成: {name} -> position={position}, y={y}, 区域=({left},{upper},{right},{lower})")

    print(f"\n完成！输出目录：{output_dir}")

if __name__ == '__main__':
    main()
