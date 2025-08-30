import pyautogui
import time

loop = 10
attempt = 0

def baby():
    global attempt
    while attempt < loop:
        attempt += 1
        Coords = pyautogui.position()
        X = Coords[0]
        Y = Coords[1]
        print(f"def babyLocation{attempt}():")
        print(f" pyautogui.moveTo({X},{Y} duration = babyDropTime)")
        time.sleep(1)

def hero():
    global attempt
    while attempt < loop:
        attempt += 1
        Coords = pyautogui.position()
        X = Coords[0]
        Y = Coords[1]
        print(f"def heroLocation{attempt}():")
        print(f" pyautogui.moveTo({X},{Y} duration = heroDropTime)")
        time.sleep(1)

baby()
    