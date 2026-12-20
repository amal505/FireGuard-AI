"""FireGuard: relay control test. Disconnect pump and other contact loads."""
from gpiozero import DigitalOutputDevice
from time import sleep

RELAY_PIN = 24  # GPIO24, physical pin 18

print("Disconnect the pump and all COM/NO/NC loads before testing.")
polarity = input("Verified control-interface polarity (low/high): ").strip().lower()
if polarity not in ("low", "high"):
    raise SystemExit("Test cancelled: confirm the relay polarity first.")

try:
    with DigitalOutputDevice(RELAY_PIN, active_high=(polarity == "high"),
                             initial_value=False) as relay:
        try:
            while True:
                command = input("t=test relay for 1 second, q=quit: ").strip().lower()
                if command == "q":
                    break
                if command == "t":
                    try:
                        relay.on()
                        print("Relay ON")
                        sleep(1)
                    finally:
                        relay.off()
                    print("Relay OFF")
        finally:
            relay.off()
except KeyboardInterrupt:
    print("\nRelay test stopped.")
