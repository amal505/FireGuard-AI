"""FireGuard: HC-SR04 distance sensor bench test."""
from gpiozero import DistanceSensor
from time import sleep

TRIG = 5   # GPIO5, physical pin 29
ECHO = 6   # GPIO6, physical pin 31; use a voltage divider for 5 V ECHO

try:
    with DistanceSensor(trigger=TRIG, echo=ECHO, max_distance=2) as sensor:
        while True:
            distance_cm = sensor.distance * 100
            print(f"Distance: {distance_cm:.1f} cm")
            sleep(0.5)
except KeyboardInterrupt:
    print("\nUltrasonic test stopped.")
