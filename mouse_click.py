import pyautogui
import pyperclip
import time

def mouse_click(mouse_x, mouse_y):
    pyautogui.moveTo(mouse_x, mouse_y, duration=0.2)
    pyautogui.click()

def mouse_click_and_input(mouse_x, mouse_y, input):
    pyautogui.moveTo(mouse_x, mouse_y, duration=0.2)
    pyautogui.click()
    pyperclip.copy(input)
    pyautogui.hotkey('ctrl', 'v')
    #pyautogui.hotkey('Enter')

def login_loop():
    mouse_click_and_input(1324,482,"goubosong")
    time.sleep(1)
    mouse_click_and_input(1323,562,"goubosong123")
    time.sleep(1)
    mouse_click(1461,628)
    time.sleep(1)
    mouse_click(187, 1002)

def test1_loop(saved_file):#输入需要建品的文件和建品
    mouse_click(816, 313)
    time.sleep(1)
    mouse_click_and_input(775, 811, saved_file)
    time.sleep(1)
    mouse_click(1346, 843)
    #建品
    time.sleep(1)
    mouse_click(1058, 921)
    time.sleep(0.1)
    mouse_click(1055, 884)

    return 1