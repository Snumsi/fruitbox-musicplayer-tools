from gpiozero import Button
import pyautogui
import json
from signal import pause

def keypress(key):
    pyautogui.press(key)
    print("pressed: " + key)

with open("pin_config.json", "r") as f:
    config = json.load(f)

config = {}

BCM = [int(i) for i in list(config.keys())]

buttons = []

for pin in BCM:
    if str(pin) in config:
        if config[str(pin)]["Keypress"] is not None:
            btn = Button(pin)
            btn.when_pressed = lambda: keypress(config[str(pin)]["Keypress"])

pause()