import pyautogui
import time
import keyboard
from datetime import datetime

MARGIN = 5
MOVE = 1
INTERVAL = 120  # 秒
pyautogui.FAILSAFE = False

def clamp(val, min_val, max_val):
    return max(min_val, min(val, max_val))

while True:
    if keyboard.is_pressed('esc'):
        print("Stopped")
        break

    x, y = pyautogui.position()
    width, height = pyautogui.size()

    # 安全座標
    safe_x = clamp(x, MARGIN, width - MARGIN)
    safe_y = clamp(y, MARGIN, height - MARGIN)

    # 如果滑鼠太靠邊，重置到螢幕中心
    if safe_x <= MARGIN or safe_x >= width - MARGIN or safe_y <= MARGIN or safe_y >= height - MARGIN:
        print(datetime.now(), "Mouse too close to edge. Resetting...")
        center_x = width // 2
        center_y = height // 2
        try:
            pyautogui.moveTo(center_x, center_y, duration=0.1)
        except Exception as e:
            print("Move failed:", e)
        time.sleep(1)
        continue

    # 微移動
    new_x = clamp(safe_x + MOVE, MARGIN, width - MARGIN)
    new_y = safe_y
    try:
        pyautogui.moveTo(new_x, new_y, duration=0.05)
        pyautogui.moveTo(safe_x, safe_y, duration=0.05)

        # 點擊滑鼠右鍵
        pyautogui.click(button='right')

        print(datetime.now(), "Moved mouse safely and clicked right button.")
    except Exception as e:
        print(datetime.now(), "Mouse move/click failed:", e)

    time.sleep(INTERVAL)
