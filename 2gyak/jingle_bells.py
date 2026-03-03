from machine import Pin, PWM
from time import sleep_ms



tempo = 200

notes = [329,329,329,329,329,329,329,392,261,293,329,349,349,349,349,349,329,329,329,329,293,293,329,293,392]

duration = [1, 1, 2, 1, 1, 2, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2]

for x in range(26):
    BUZZ.freq(notes[x])
    print(notes[x])
    BUZZ.duty_u16(int(65535*0.01))
    sleep_ms(duration[x]*tempo)
    print(duration[x])
    BUZZ.duty_u16(0)
    sleep_ms(100)


