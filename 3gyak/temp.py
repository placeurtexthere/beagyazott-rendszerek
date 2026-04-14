import machine
import time

led = machine.Pin(25, machine.Pin.OUT)

adcpin = 4
temp_sensor = machine.ADC(adcpin)

def readTempSensor():
    adc_val = temp_sensor.read_u16()
    um = (3.3/65535) * adc_val
    temp = 27 - (um - 0.706)/0.001721
    return round(temp, 1)

while True:
    temperature = readTempSensor()
    print(temperature)
    led.toggle()
    time.sleep(0.1)
    led.toggle()
    time.sleep(0.5)