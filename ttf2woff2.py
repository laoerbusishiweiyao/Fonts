# batch_convert_to_woff2.py
import os
from fontTools.ttLib import TTFont

def main():
    # 获取用户输入的文件夹路径
    folder = input("请输入要转换字体的文件夹路径（直接回车则使用当前目录）: ").strip()

    # 如果用户直接回车，使用当前目录
    if not folder:
        folder = "."

    # 检查路径是否存在
    if not os.path.exists(folder):
        print(f"❌ 错误: 路径 '{folder}' 不存在！")
        return

    # 检查是否是目录
    if not os.path.isdir(folder):
        print(f"❌ 错误: '{folder}' 不是一个文件夹！")
        return

    # 获取文件夹中所有 .ttf 文件
    ttf_files = [
        f for f in os.listdir(folder)
        if os.path.isfile(os.path.join(folder, f)) and f.lower().endswith('.ttf')
    ]

    if not ttf_files:
        print(f"⚠️  提示: 在 '{folder}' 中未找到任何 .ttf 文件。")
        return

    print(f"🔍 找到 {len(ttf_files)} 个 TTF 文件，开始转换...")

    success_count = 0
    for filename in ttf_files:
        input_path = os.path.join(folder, filename)
        output_path = os.path.join(folder, filename[:-4] + '.woff2')

        print(f"正在转换: {filename} → {filename[:-4]}.woff2")

        try:
            font = TTFont(input_path)
            font.flavor = "woff2"
            font.save(output_path)
            print(f"✅ 成功: {filename[:-4]}.woff2")
            success_count += 1
        except Exception as e:
            print(f"❌ 失败: {filename} - {e}")

    print(f"\n批量转换完成！成功: {success_count}/{len(ttf_files)}")

if __name__ == "__main__":
    main()