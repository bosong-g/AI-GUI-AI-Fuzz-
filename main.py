import pyautogui
import subprocess
import time

import information_acquisition
import mouse_click
import display
import project_picture_get
import deepseek_chat
#查询窗口
#information_acquisition.list_all_windows()

#打开应用
proc = subprocess.Popen(r"D:\2026summer\LingqueAssistant\lq-assistant.exe")
time.sleep(2)
#拿到窗口对象并最大化
win = pyautogui.getWindowsWithTitle("灵雀助手")[0]
win.maximize()
time.sleep(1)

def main():
    login_flag = True
    login_number = 0
    login_test_number = 1

    compare_flag = 0
    next_step = 0
    single_flag = 0
    while True:
        #获取坐标
        # mouse_return = information_acquisition.mouse_position()
        # print(mouse_return)
        # display.display(mouse_return)

        #查看识别效果
        # re = project_picture_get.project_picture_get(751, 573, 1378, 691, "批量建品完成", 2)
        # print(re)

        if login_flag:
            saved_file = deepseek_chat.deepseek_chat("请生成20条数据", 1)
            print(saved_file)
            single_flag = 1

            while single_flag:
                compare_flag = mouse_click.test1_loop(saved_file)
                print(compare_flag)
                #获取文字提取的图片
                while compare_flag:
                    next_step = project_picture_get.project_picture_get(751, 573, 1378, 691, "批量建品完成", 1)
                    compare_flag = not next_step

                while next_step:
                    next_step = not project_picture_get.project_picture_get(751, 573, 1378, 691, 1, 2)
                    if next_step:
                        target_dir = r'C:\Users\洛\AppData\Local\Lingque\data\tooldata\25\com.lingque.mtapi'
                        saved_file = deepseek_chat.deepseek_chat(deepseek_chat.read_latest_failed_csv(target_dir),2)
                        compare_flag = 0
                        next_step = 0
                    else:
                        single_flag = 0
                    break

            login_number += 1
            if login_number < login_test_number:
                login_flag = True
            else:
                login_flag = False

            deepseek_chat.memory_clean()

        time.sleep(1)

if __name__ == "__main__":
    main()








