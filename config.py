from evdev import ecodes.ecodes
from dataclasses import dataclass
from typing import Optional, Any


@dataclass
class Binding:
    pin: int
    bcm: int
    function: Optional[str]
    keypress: Optional[Any]

example = Binding(pin=999, bcm=999, function="Testing", keypress=ecodes["Key_ENTER"])


bindings = [
    Binding(pin=7,   bcm=4,  function=None, keypress=None),
    Binding(pin=29,  bcm=5,  function=None, keypress=None),
    Binding(pin=31,  bcm=6,  function=None, keypress=None),
    Binding(pin=26,  bcm=7,  function=None, keypress=None),
    Binding(pin=24,  bcm=8,  function=None, keypress=None),
    Binding(pin=21,  bcm=9,  function=None, keypress=None),
    Binding(pin=19,  bcm=10, function=None, keypress=None),
    Binding(pin=23,  bcm=11, function=None, keypress=None),
    Binding(pin=32,  bcm=12, function=None, keypress=None),
    Binding(pin=33,  bcm=13, function=None, keypress=None),
    Binding(pin=36,  bcm=16, function=None, keypress=None),
    Binding(pin=11,  bcm=17, function=None, keypress=None),
    Binding(pin=12,  bcm=18, function=None, keypress=None),
    Binding(pin=35,  bcm=19, function=None, keypress=None),
    Binding(pin=38,  bcm=20, function=None, keypress=None),
    Binding(pin=40,  bcm=21, function=None, keypress=None),
    Binding(pin=15,  bcm=22, function=None, keypress=None),
    Binding(pin=16,  bcm=23, function=None, keypress=None),
    Binding(pin=18,  bcm=24, function=None, keypress=None),
    Binding(pin=22,  bcm=25, function=None, keypress=None),
    Binding(pin=37,  bcm=26, function=None, keypress=None),
    Binding(pin=13,  bcm=27, function=None, keypress=None),
]
