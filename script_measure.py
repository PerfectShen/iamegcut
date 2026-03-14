"""
测量脚本：在图片上画出行分割线和头像位置标注，输出标注图供校准
用法：/Users/wangshen/Documents/code/python/projects/lc-env/bin/python3 script_measure.py <图片路径>
"""

import sys
from PIL import Image, ImageDraw, ImageFont

# ============================================================
# 配置 — 根据目测初始值调整，看标注图后再修正
# ============================================================

Y_FIRST_ROW = 270       # 第一行起始 Y（顶部偏移）
ROW_HEIGHT = 195        # 每行高度
ROW_COUNT = 9           # 行数
AVATAR_X = 30           # 头像左边距 X
AVATAR_SIZE = 120       # 头像大小（正方形）

# ============================================================

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'resource/origin/1.png'
    img = Image.open(path).convert('RGB')
    draw = ImageDraw.Draw(img)
    w, h = img.size

    print(f"图片尺寸: {w} x {h}")

    for i in range(ROW_COUNT):
        row_y = Y_FIRST_ROW + i * ROW_HEIGHT

        # 画行分割线（红色）
        draw.line([(0, row_y), (w, row_y)], fill=(255, 0, 0), width=3)

        # 画头像框（绿色）
        avatar_y = row_y + (ROW_HEIGHT - AVATAR_SIZE) // 2
        draw.rectangle(
            [AVATAR_X, avatar_y, AVATAR_X + AVATAR_SIZE, avatar_y + AVATAR_SIZE],
            outline=(0, 255, 0), width=3
        )

        # 标注行号和 Y 坐标
        draw.text((AVATAR_X + AVATAR_SIZE + 10, row_y + 5), f"row{i+1} y={row_y}", fill=(255, 255, 0))
        print(f"行 {i+1}: row_y={row_y}, avatar_y={avatar_y}")

    # 画最后一行结束线
    end_y = Y_FIRST_ROW + ROW_COUNT * ROW_HEIGHT
    draw.line([(0, end_y), (w, end_y)], fill=(255, 0, 0), width=3)

    out_path = 'measure_output.png'
    img.save(out_path)
    print(f"\n标注图已保存：{out_path}")

if __name__ == '__main__':
    main()
