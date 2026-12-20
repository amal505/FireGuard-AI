"""FireGuard: servo nozzle-position test, without pump activation."""
from gpiozero import AngularServo
from time import sleep

SERVO_PIN = 18  # GPIO18, physical pin 12

print("Use a separate regulated servo supply and a common ground.")
print("Disconnect the nozzle linkage if it may bind.")

try:
    with AngularServo(SERVO_PIN, min_angle=-90, max_angle=90,
                      min_pulse_width=0.001, max_pulse_width=0.002,
                      initial_angle=None) as servo:
        try:
            while True:
                command = input("l=left, c=center, r=right, q=quit: ").strip().lower()
                if command == "q":
                    break
                angles = {"l": -30, "c": 0, "r": 30}
                if command in angles:
                    servo.angle = angles[command]
                    print(f"Servo position: {angles[command]} degrees")
                    sleep(1)
                    servo.detach()
        finally:
            servo.detach()
except KeyboardInterrupt:
    print("\nServo test stopped.")
