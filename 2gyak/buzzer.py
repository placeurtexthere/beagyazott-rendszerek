from machine import Pin, PWM
from time import sleep_ms



BUZZ = PWM(Pin(22))
BUZZ.freq(80)
BUZZ.duty_u16(500)
sleep_ms(1000)
BUZZ.duty_u16(0)

