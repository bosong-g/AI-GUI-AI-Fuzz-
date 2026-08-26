from PIL import ImageGrab
import os
from datetime import datetime

import word_processing

def project_picture_get(x1, y1, x2, y2, target_compare, compare_class):
    save_dir = "picture"

    # 清空/创建目录
    if os.path.exists(save_dir):
        for file in os.listdir(save_dir):
            file_path = os.path.join(save_dir, file)
            if os.path.isfile(file_path):
                os.remove(file_path)
    else:
        os.makedirs(save_dir)

    # 1. 截全屏
    screenshot = ImageGrab.grab()

    # 2. 裁剪区域
    crop_box = (x1, y1, x2, y2)
    cropped = screenshot.crop(crop_box)

    # 3. 只生成一次时间戳
    timestamp = datetime.now()
    time_str = timestamp.strftime('%Y-%m-%d %H:%M:%S')
    filename = f"screenshot_{timestamp.strftime('%Y%m%d_%H%M%S')}.png"

    filepath = os.path.join(save_dir, filename)
    cropped.save(filepath)

    print(f"裁剪截图已保存：{filepath}")
    print(f"当前时间：{time_str}")

    print("---开始识别---")

    compare_flag = word_processing.word_processing(time_str, target_compare, compare_class)
    return compare_flag
