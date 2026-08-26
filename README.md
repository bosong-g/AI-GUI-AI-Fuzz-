# AI_Fuzz_Testing_Framework
融合 DeepSeek大模型 + pywinauto/pyautogui + EasyOCR，实现对桌面应用的全自动随机输入测试与结果智能分析。

> 基于 **多模态感知 (OCR)** 与 **大语言模型 (LLM)** 驱动的无侵入式 GUI 自动化测试工具。
> 针对小规模团队 UI 变动频繁、人工回归成本高的痛点，实现“数据生成 -> 自动注入 -> 结果自愈”的智能闭环。

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![DeepSeek](https://img.shields.io/badge/LLM-DeepSeek--V4-green.svg)](https://deepseek.com/)
[![OCR](https://img.shields.io/badge/OCR-EasyOCR-red.svg)](https://github.com/JaidedAI/EasyOCR)

---

## ✨ 核心亮点 (Highlights)

- **🧠 AI 驱动的数据变异 (Fuzz Testing)**：调用 DeepSeek 大模型动态生成海量随机商品测试数据，突破传统等价类划分的局限。
- **🔄 闭环“失败回灌”机制 (Self-Healing)**：创新性地将系统报错日志反馈给 AI，让模型理解错误原因并**仅修正错误数据**重新注入，极大提升自动化容错率。
- **👁️ 多模态 UI 感知**：结合 `EasyOCR` 与 `Pillow` 图像预处理（灰度化、二值化、中值滤波），精准识别软件界面弹窗及数据结果，弥补传统坐标点击“看不见”的缺陷。
- **🤖 RPA 流程编排**：基于 `PyAutoGUI` 封装原子化操作库，实现“登录 -> 上传CSV -> 点击建品 -> 结果校验”全链路无人值守执行。

---

## 🗺️ 系统架构流程图 (System Flowchart)

```mermaid
graph TD
    A[启动主程序] --> B{检查登录状态};
    B -- 首次登录 --> C[DeepSeek API<br>生成20条随机商品CSV];
    C --> D[PyAutoGUI模拟点击<br>上传CSV文件并点击"建品"];
    D --> E[截图模块<br>截取结果区域];
    
    E --> F{OCR识别模式判断};
    F -- 文本模式 --> G[检查是否含"批量建品完成"];
    F -- 数字模式 --> H[提取数字列表<br>判断第2个数是否为0];
    
    G -- 成功 --> I[流程结束, 清理记忆];
    G -- 失败/未找到 --> J[读取本地失败日志CSV];
    H -- 数字为0(异常) --> J;
    H -- 数字不为0(正常) --> I;
    
    J --> K[DeepSeek 修正模式<br>仅重新生成错误商品数据];
    K --> D;
    
    I --> L[结束/等待下一轮];
