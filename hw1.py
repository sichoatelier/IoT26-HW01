# -*- coding: utf-8 -*-
import RPi.GPIO as GPIO
import time

led_pin = 4                

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)      
GPIO.setup(led_pin, GPIO.OUT)

try:
    for i in range(10):
        print(f"{i+1} times")
        GPIO.output(led_pin, 1)    # LED ON
        time.sleep(1)
        GPIO.output(led_pin, 0)    # LED OFF
        time.sleep(1)
finally:
    GPIO.cleanup()                
