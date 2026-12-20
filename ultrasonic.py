from gpiozero import DistanceSensor
from time import sleep

TRIG = 5  
ECHO = 6  

try:
    with DistanceSensor(trigger=TRIG, echo=ECHO, max_distance=2) as sensor:
        while True:
            distance_cm = sensor.distance * 100
            print(f"Distance: {distance_cm:.1f} cm")
            sleep(0.5)
except KeyboardInterrupt:
    print("\nUltrasonic test stopped.")
