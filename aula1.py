import pyautogui as pa
import time

pa.Pause=2
pa.press('win')
pa.write("google")
pa.press('Enter')
time.sleep(3)
pa.write("youtube.com")
pa.press('Enter')