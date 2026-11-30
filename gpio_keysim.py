from gpiozero import Button
from config import bindings
from signal import pause
from evdev import UInput, ecodes
from time import sleep

with UInput() as keyboard:

    def keypress(key):
        keyboard.write(ecodes.EV_KEY, key, 1)
        keyboard.syn()
        sleep(0.1)
        keyboard.write(ecodes.EV_KEY, key, 0)
        keyboard.syn()
        print(f"pressed: {key}")

    for binding in bindings:
        if binding.keypress is not None:
            print(f"Bound Pin {binding.pin} to {binding.keypress}. function: {binding.function}")
            btn = Button(binding.bcm, bounce_time = 0.15)
            btn.when_pressed = lambda key=binding.keypress: keypress(key)

    pause()