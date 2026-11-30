#!/bin/bash

sudo apt install python
sudo apt install python3-evdev
sudo modprobe uinput

python -m venv venv
source venv/bin/activate
pip install evdev
pip install gpiozero

echo "Setup complete"