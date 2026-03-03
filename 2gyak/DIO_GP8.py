from machine import Pin
from time import sleep

led = machine.Pin(25, machine.Pin.OUT)
GP8_in = machine.Pin(8, machine.Pin.IN, machine.Pin.PULL_DOWN)

while True:
    if GP8_in.value() == 0:
        led.toggle()
    print(GP8_in.value())
    time.sleep(0.5)