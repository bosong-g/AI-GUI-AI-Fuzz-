import pyautogui
import time
from pynput import mouse

def mouse_position():
    print("请点击鼠标左键获取坐标...")
    coords = None

    def on_click(x, y, button, pressed):
        nonlocal coords
        if button == mouse.Button.right and pressed:
            return False  # 停止监听
        if button == mouse.Button.left and pressed:
            coords = (x, y)
            #print(f"获取到坐标：({x}, {y})")
            return False  # 获取后停止

    with mouse.Listener(on_click=on_click) as listener:
        listener.join()

    return coords  # 返回坐标或 None

def list_all_windows():
    print("=" * 60)
    print("当前系统所有窗口列表")
    print("=" * 60)

    windows = pyautogui.getWindowsWithTitle("")
    if not windows:
        print("未检测到任何窗口（可能 pywin32 未安装）")
        return

    count = 0
    for win in windows:
        title = win.title.strip()
        if not title:
            continue
        count += 1
        print(f"[{count:02d}] 标题: {title}")
        print(f"     位置: ({win.left}, {win.top})")
        print(f"     大小: {win.width} x {win.height}")
        print(f"     激活: {win.isActive}")
        print(f"     最小化: {win.isMinimized}")
        print(f"     最大化: {win.isMaximized}")
        print("-" * 60)

    print(f"共检测到 {count} 个窗口")

if __name__ == "__main__":
    list_all_windows()

