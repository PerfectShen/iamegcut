"""
自动测量：通过扫描像素找到每行分割线的精确位置
"""
import sys
import numpy as np
from PIL import Image, ImageDraw

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'resource/origin/1.png'
    img = Image.open(path).convert('RGB')
    arr = np.array(img)
    w, h = img.size
    print(f"图片尺寸: {w} x {h}")

    # 计算每行像素的平均亮度（只看左侧内容区，排除右侧按钮）
    # 抖音深色背景行分割线是略亮的细线
    region = arr[:, 0:800, :]  # 只看左侧800px
    row_brightness = region.mean(axis=(1, 2))  # 每行平均亮度

    # 找亮度变化较大的区域（行与行之间的分割）
    # 先找出内容区域（亮度 > 30 的行，排除纯黑背景）
    content_rows = np.where(row_brightness > 30)[0]
    
    if len(content_rows) == 0:
        print("未找到内容区域")
        return

    # 找亮度的局部最小值（分割线通常是暗线）
    # 用滑动窗口找每段内容的起始和结束
    from scipy.signal import find_peaks
    
    # 对亮度做平滑
    from numpy.convolve import convolve
    smoothed = np.convolve(row_brightness, np.ones(5)/5, mode='same')
    
    # 找局部最小值（分割线）
    # 在内容区域内（y > 200）找亮度低谷
    search_region = smoothed[200:]
    valleys, props = find_peaks(-search_region, distance=150, prominence=5)
    valleys = valleys + 200  # 还原偏移

    print(f"\n检测到 {len(valleys)} 条分割线:")
    for v in valleys:
        print(f"  y = {v}, 亮度 = {row_brightness[v]:.2f}")

    # 画标注图
    out = img.copy()
    draw = ImageDraw.Draw(out)
    for v in valleys:
        draw.line([(0, v), (w, v)], fill=(255, 0, 0), width=3)
        draw.text((10, v + 3), f"y={v}", fill=(255, 255, 0))

    out.save('measure_auto.png')
    print("\n标注图已保存: measure_auto.png")

if __name__ == '__main__':
    main()
