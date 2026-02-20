import os
from PIL import Image
import sys

# 配置
SOURCE_DIR = 'image'      # 原图目录
TARGET_DIR = 'image'      # 输出目录（覆盖原图）
MAX_WIDTH = 1080          # 1080px 是手机端性能与清晰度的甜点位
QUALITY = 70              # 手机屏幕像素密度高，70 质量几乎看不出差异

def compress_images():
    # 检查是否安装了 Pillow
    try:
        import PIL
    except ImportError:
        print("❌ 缺少必要的库，请先运行: pip install Pillow")
        return

    if not os.path.exists(SOURCE_DIR):
        print(f"❌ 找不到目录: {SOURCE_DIR}")
        return

    print(f"🚀 开始压缩 {SOURCE_DIR} 下的图片...")
    
    count = 0
    saved_space = 0

    for root, dirs, files in os.walk(SOURCE_DIR):
        for file in files:
            if file.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
                file_path = os.path.join(root, file)
                
                try:
                    with Image.open(file_path) as img:
                        # 获取原文件大小
                        original_size = os.path.getsize(file_path)
                        
                        # 1. 调整尺寸 (如果宽度超过 MAX_WIDTH)
                        if img.width > MAX_WIDTH:
                            ratio = MAX_WIDTH / img.width
                            new_height = int(img.height * ratio)
                            img = img.resize((MAX_WIDTH, new_height), Image.Resampling.LANCZOS)
                        
                        # 2. 转换格式并压缩
                        # 如果是 PNG 且没有透明度，转为 JPG 以减小体积
                        if img.format == 'PNG' and img.mode != 'RGBA':
                            img = img.convert('RGB')
                            save_path = os.path.splitext(file_path)[0] + '.jpg'
                        else:
                            save_path = file_path

                        # 修正方向 (手机拍的照片容易旋转)
                        try:
                            from PIL import ImageOps
                            img = ImageOps.exif_transpose(img)
                        except:
                            pass

                        # 保存
                        img.save(save_path, quality=QUALITY, optimize=True)
                        
                        # 计算节省空间
                        new_size = os.path.getsize(save_path)
                        diff = original_size - new_size
                        if diff > 0:
                            saved_space += diff
                            print(f"✅ 优化: {file} | -{diff/1024:.1f}KB")
                        else:
                            print(f"ok: {file}")
                        
                        count += 1

                except Exception as e:
                    print(f"⚠️ 跳过: {file} ({str(e)})")

    print(f"\n✨ 完成！共处理 {count} 张图片，节省空间 {saved_space/1024/1024:.2f} MB")
    print("👉 现在重新上传代码，加载速度将飞起来！")

if __name__ == '__main__':
    compress_images()
