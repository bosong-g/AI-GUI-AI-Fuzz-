from openai import OpenAI
import json
import os
from datetime import datetime
import glob

"""
读取指定目录下最新的'美团批量建品-失败清单-*.csv'文件并打印内容
:param directory: CSV 文件所在的目录路径
"""
def read_latest_failed_csv(directory):
    pattern = os.path.join(directory, '美团批量建品-失败清单-*.csv')
    csv_files = glob.glob(pattern)

    if not csv_files:
        print("该目录下没有找到符合条件的 CSV 文件。")
        return None

    latest_file = max(csv_files, key=os.path.getmtime)
    print(f"正在读取最新文件：{latest_file}\n{'-' * 60}")

    encodings = ['utf-8-sig', 'gbk', 'utf-8']
    for enc in encodings:
        try:
            with open(latest_file, 'r', encoding=enc, newline='') as f:
                # 一次性读取全部内容
                full_text = f.read()
                print(full_text)          # 一次性打印
            return full_text             # 顺便返回，方便后续用
        except UnicodeDecodeError:
            continue
        except Exception as e:
            print(f"读取文件时出错：{e}")
            return None
"""
将模型生成的 CSV 文本保存为文件到当前工作目录。
文件名默认带时间戳，避免覆盖。

param csv_content: 模型返回的 CSV 格式字符串
param filename: 可选，自定义文件名（不含 .csv 后缀）
"""
def save_to_csv(csv_content, filename=None):

    try:
        # 生成时间戳，格式：20260814_153012
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # 如果没传 filename，就自动生成带时间的名字
        if filename is None:
            filename = f"./csv_test_project/supermarket_data_{timestamp}.csv"
        else:
            # 用户传了名字，也加上时间戳，防止重复
            name_without_ext = os.path.splitext(filename)[0]
            filename = f"{name_without_ext}_{timestamp}.csv"

        # 去除首尾可能多余的空行或空格
        cleaned_content = csv_content.strip()

        # 写入当前工作目录
        with open(filename, "w", encoding="utf-8") as f:
            f.write(cleaned_content)

        print(f"CSV 文件已保存至: {os.path.abspath(filename)}")

        return os.path.abspath(filename)

    except Exception as e:
        print(f"保存 CSV 文件失败: {e}")

def deepseek_chat(sentence_recognition, generate_mode):
    client = OpenAI(
        api_key='你自己的api_key',
        base_url="https://api.deepseek.com"
    )

    HISTORY_FILE = "./memory/chat_history.json"

    SYSTEM_PROMPT = "你是一个测试数据生成器。"
    sentence = sentence_recognition
    match generate_mode:
        case 1:
            SYSTEM_PROMPT = """你是一个测试数据生成器。请帮我生成指定条数的模拟超市商品数据，严格按照以下CSV格式输出：
        
            商品名称,图片
            豆腐 1块 2.5元,D:\\2026summer\\pycharm _study\\Test_1\\test_1.jpg
            金针菇 200克 3.2元,D:\\2026summer\\pycharm _study\\Test_1\\test_2.jpg
        
            要求：
            1. 第一列为“商品名称”，格式必须是“商品名 + 空格 + 规格 + 空格 + 价格 + 元 + 空格 + 后续对话需要添加的”，例如“西红柿 500克 3.5元”。商品名称、规格、价格请随机生成，符合常见生鲜或食品的实际情况，价格可以是小数。
            2. 第二列为“图片”路径，格式为 `D:\\2026summer\\pycharm _study\\Test_1\\test_N.jpg`，其中 N 为从 1 到 4 的数字。
            3. 表头必须保留，数据从第二行开始。
            4. 只输出CSV纯文本数据，绝对不要包含任何解释性文字、问候语，也不要用 markdown 代码块标记包裹输出内容。
            5. 生成的数量由用户指定。
            """
        case 2:
            sentence = f"""
            你需要根据用户提供的前一次生成数据的失败原因，修正并重新生成CSV数据。

            基础CSV格式：
            商品名称,图片
            豆腐 1块 2.5元,D:\\2026summer\\pycharm _study\\Test_1\\test_1.jpg 

            输出要求：
            - 只用这次输出错误的商品，正确的不用再次输出了
            - 只输出CSV纯文本，不要任何解释性文字，不要用markdown代码块包裹
            - 表头根据实际需要的列动态扩展
            
            失败原因：
            {sentence_recognition}
            """
            


    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            messages = json.load(f)
    else:
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]

    # 用户本轮输入
    messages.append({"role": "user", "content": sentence})

    response = client.chat.completions.create(
        model="deepseek-v4-flash",
        messages=messages,
        stream=False,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}}
    )

    reply = response.choices[0].message.content
    print("deepseek：", reply)

    saved_file = save_to_csv(reply)

    messages.append(response.choices[0].message.model_dump())

    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(messages, f, ensure_ascii=False, indent=2)

    return saved_file

#清空记忆
def memory_clean():
    HISTORY_FILE = "./memory/chat_history.json"
    if os.path.exists(HISTORY_FILE):
        os.remove(HISTORY_FILE)
    messages = []

#引用示例
# deepseek_chat("请生成15条数据",1)

# target_dir = r'C:\Users\洛\AppData\Local\Lingque\data\tooldata\25\com.lingque.mtapi'
# deepseek_chat(read_latest_failed_csv(target_dir),2)

# memory_clean()