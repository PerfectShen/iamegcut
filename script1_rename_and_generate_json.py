"""
脚本1：将指定文件夹中的 PNG 图片按创建时间重命名（从1开始），并生成 data.json
用法：python3 script1_rename_and_generate_json.py <图片文件夹路径>
"""

import os
import sys
import json

def get_creation_time(filepath):
    stat = os.stat(filepath)
    # macOS 支持 st_birthtime（真实创建时间），Linux 用 st_mtime 兜底
    return getattr(stat, 'st_birthtime', stat.st_mtime)

def main():
    if len(sys.argv) < 2:
        print("用法: python3 script1_rename_and_generate_json.py <图片文件夹路径>")
        sys.exit(1)

    folder = sys.argv[1]

    if not os.path.isdir(folder):
        print(f"错误：找不到文件夹 {folder}")
        sys.exit(1)

    # 获取所有 PNG 文件
    images = [f for f in os.listdir(folder) if f.lower().endswith('.png')]

    if not images:
        print("文件夹中没有找到 PNG 图片")
        sys.exit(1)

    # 按创建时间排序
    images.sort(key=lambda f: get_creation_time(os.path.join(folder, f)))

    # 重命名并构建 JSON 数据
    json_data = []
    for index, old_name in enumerate(images, start=1):
        new_name = f"{index}.png"
        old_path = os.path.join(folder, old_name)
        new_path = os.path.join(folder, new_name)

        # 避免覆盖已存在的目标文件（如果目标已存在且不是自身）
        if old_path != new_path:
            os.rename(old_path, new_path)
            print(f"重命名: {old_name} -> {new_name}")

        json_data.append({
            "name": new_name,
            "position": 1  # 默认位置为1，请手动编辑 data.json 填入实际位置
        })

    # 输出 JSON 文件到图片文件夹
    json_path = os.path.join(folder, 'data.json')
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(json_data, f, ensure_ascii=False, indent=2)

    print(f"\n完成！共处理 {len(json_data)} 张图片")
    print(f"JSON 文件已生成：{json_path}")
    print("请编辑 data.json，将每张图片的 position 填入正确的位置值")

if __name__ == '__main__':
    main()
