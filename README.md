# AI_Fuzz_Testing_Framework
融合 DeepSeek大模型 + pywinauto/pyautogui + EasyOCR，实现对桌面应用的全自动随机输入测试与结果智能分析。
AI-Fuzz/
├── main.py                 # 主程序入口，循环控制
├── deepseek_chat.py        # DeepSeek API交互，数据生成与修正
├── mouse_click.py          # 鼠标操作封装（点击、粘贴输入）
├── project_picture_get.py  # 截图+OCR调用
├── word_processing.py      # OCR结果解析，支持文本/数字两种判断
├── information_acquisition.py  # 窗口枚举、鼠标坐标获取（辅助工具）
├── display.py              # tkinter浮窗显示信息（调试用）
├── picture/                # 截图临时存放目录（自动清理）
├── memory/                 # 存储对话历史（chat_history.json）
├── csv_test_project/       # 生成的CSV测试数据存放目录 
└── models/                 # EasyOCR模型缓存（可选）
