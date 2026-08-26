import tkinter as tk

def display(display):

    root = tk.Tk()
    root.title("置顶文本")

    # 1. 设置窗口大小：宽300像素，高100像素
    root.geometry("300x100")

    # 2. 设置窗口位置：距离屏幕左边100像素，上边150像素
    # 格式："宽x高+X偏移+Y偏移"，X向右为正，Y向下为正
    root.geometry("+100+150")

    # 3. 设置文字大小：使用font参数，指定字体和大小
    # 格式：(字体名称, 字号, 字体样式)
    label = tk.Label(
        root,
        text=display,
        font=("微软雅黑", 16, "bold")  # 微软雅黑，16号字，加粗
    )
    label.pack(pady=20)  # pady增加上下边距，让文字不贴边

    # 4. 设置窗口置顶
    root.attributes('-topmost', True)

    # 5. 可选：禁止窗口缩放（保持固定大小）
    root.resizable(False, False)

    root.mainloop()