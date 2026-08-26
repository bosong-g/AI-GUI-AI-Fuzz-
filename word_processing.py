import easyocr
from PIL import Image, ImageFilter
import numpy as np

reader = easyocr.Reader(['ch_sim'], gpu=True, model_storage_directory='./models')


def check_result(text_lines):
    """
    判断text_lines中的第二个数字是否为零
    为零时返回1，不为零时返回0
    """
    # 提取所有数字
    numbers = []
    for line in text_lines:
        # 尝试从每行中提取数字
        # 处理可能包含数字和中文混合的情况
        digits = ''.join(filter(str.isdigit, line))
        if digits:  # 如果这行包含数字
            try:
                num = int(digits)
                numbers.append(num)
            except ValueError:
                continue

    print(f"提取到的数字列表: {numbers}")

    # 检查是否有至少两个数字
    if len(numbers) >= 2:
        second_number = numbers[1]  # 第二个数字（索引为1）
        print(f"第二个数字: {second_number}")

        if second_number == 0:
            return 1  # 第二个数字为零，返回1
        else:
            return 0  # 第二个数字不为零，返回0
    else:
        print("警告：未找到足够的数字")
        return 0  # 默认返回0，或者根据需求调整

def word_processing(picture_time, target_compare, compare_class):
    # 1. 构建图片路径
    clean_time = picture_time.replace('-', '').replace(':', '').replace(' ', '_')
    filename = f"./picture/screenshot_{clean_time}.png"

    #设定全局变量用
    results = reader.readtext(filename)

    match compare_class:
        case 1:
            # 识别图片
            results = reader.readtext(filename)
        case 2:
            # 打开原图
            image = Image.open(filename)

            # 预处理：灰度化 + 二值化
            image = image.convert('L').point(lambda x: 255 if x > 230 else 0)

            # 放大 + 去噪
            image = image.resize((image.width * 2, image.height * 2), Image.LANCZOS)
            image = image.filter(ImageFilter.MedianFilter())

            # 关键修复：将 PIL.Image 转换为 numpy 数组
            img_np = np.array(image)

            # 识别图片
            results = reader.readtext(img_np)

    # 4. 提取所有识别出的文字（按顺序）
    text_lines = [item[1] for item in results]

    # 5. 打印识别结果
    print("---识别结果---")
    for line in text_lines:
        print(line)

    result_code = 0
    match compare_class:#我们需要在文本模式时比较target_compare与识别值，然后在数字模式时执行上面的check_result
        case 1:
            # 文本模式：检查是否包含target_compare
            print(f"目标文本: {target_compare}")

            # 方法1：将所有文本合并后检查（适合跨行匹配）
            full_text = ''.join(text_lines)
            if target_compare in full_text:
                result_code = 1
                print(f"✓ 找到目标文本: {target_compare}")
        case 2:
            result_code = check_result(text_lines)
            print(f"判断结果: {result_code}")

    return result_code
