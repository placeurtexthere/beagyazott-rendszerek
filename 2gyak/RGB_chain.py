from machine import Pin
from neopixel import NeoPixel
from time import sleep


LED_pin = Pin(6)
LED_chain = NeoPixel(LED_pin, 8)


for i in range(8):
    LED_chain[i] = (255, 0, 0)
LED_chain.write()
sleep(1)

for i in range(8):
    LED_chain[i] = (0, 255, 0)
LED_chain.write()
sleep(1)

for i in range(8):
    LED_chain[i] = (0, 0, 255)
LED_chain.write()
sleep(1)


for i in range(8):
    LED_chain[i] = (0, 0, 0)
LED_chain.write()
sleep(1)

for i in range(8):
    LED_chain[i] = (255, 255, 255)
LED_chain.write()
sleep(1)