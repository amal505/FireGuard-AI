"""FireGuard: digital flame-sensor output test (no actuator control)."""
from gpiozero import DigitalInputDevice
from time import sleep

FLAME_PIN = 25   # GPIO25, physical pin 22
# Set this to False only if testing confirms D0 goes HIGH on detection.
ACTIVE_LOW = True

try:
    with DigitalInputDevice(FLAME_PIN, pull_up=None,
                            active_state=not ACTIVE_LOW) as flame:
        while True:
            # .value is 1 when the configured active state is present.
            detected = bool(flame.value)
            raw_d0 = int(detected != ACTIVE_LOW)
            if detected:
                print(f"D0 = {raw_d0} | Flame-like signal detected")
            else:
                print(f"D0 = {raw_d0} | No flame-like signal")
            sleep(0.5)
except KeyboardInterrupt:
    print("\nFlame sensor test stopped.")
