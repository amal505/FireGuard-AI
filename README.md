# FireGuard AI — Raspberry Pi 5 hardware tests

Five standalone Python scripts for the FireGuard robot. Test each component separately before integrating movement, vision, sensor readings and supervised water delivery.

## Setup

Use current Raspberry Pi OS with Python 3 and the Pi 5-compatible GPIO Zero lgpio backend:

```bash
sudo apt update
sudo apt install python3-gpiozero python3-lgpio
export GPIOZERO_PIN_FACTORY=lgpio
```

Run a single script at a time:
```bash
python3 ultrasonic.py
python3 flame_sensor.py
python3 dc_motors.py
python3 relay.py
python3 servo.py
```

Press Ctrl+C to stop a continuous sensor test. Use the on-screen commands to test the motors, relay and servo. The actuator tests are deliberately time-limited; these are not the autonomous integrated control program.

## GPIO map

GPIO Zero uses BCM GPIO numbers, not the physical pin numbers.

| Component terminal | BCM GPIO | Physical pin | Breadboard |
|---|---:|---:|---|
| L298N ENA | 12 | 32 | row 1* |
| L298N IN1 | 17 | 11 | row 2* |
| L298N IN2 | 27 | 13 | row 3* |
| L298N IN3 | 22 | 15 | row 4* |
| L298N IN4 | 23 | 16 | row 5* |
| L298N ENB | 13 | 33 | row 7 |
| Flame D0 | 25 | 22 | A13/B13 |
| Servo signal | 18 | 12 | A14/B14 |
| Relay IN | 24 | 18 | A10/B10 (via suitable interface) |
| Ultrasonic TRIG | 5 | 29 | new, unused row |
| Ultrasonic ECHO | 6 | 31 | new, unused row, protected input |

*Motor rows 1–5 follow the reconstructed wiring plan; check the actual connections. The ultrasonic GPIO assignments are newly selected because it was mounted but not previously connected. Flame VCC (A12/B12) is physical pin 1 (3.3 V), only for a module rated for 3.3 V. Flame GND and the logic circuits share the ground rail (physical pin 6). Flame AO is unused.

## Checks before testing

- **Power:** Turn the Pi and all external supplies off before changing wires. Do not feed the 7.4 V battery directly into the Pi. Use a suitable regulated Pi 5 USB-C power supply (or a correctly rated buck converter and appropriate USB-C power arrangement). Do not power the motors, pump or servo from the GPIO pins or the Pi's 5 V rail. Check all voltage/current ratings and shared signal ground.
- **Ultrasonic HC-SR04:** Use a voltage divider on a standard 5 V ECHO output. The documented example uses a 330 ohm resistor from ECHO to the GPIO6 junction and a 470 ohm resistor from that junction to GND. TRIG connects to GPIO5, VCC to the rated 5 V supply, GND to common ground. Do not connect a 5 V ECHO directly to GPIO6. Make sure the exact sensor model supports this wiring. A distance reading is not evidence of fire distance; out-of-range or failed readings must be handled separately before autonomous movement.
- **Motor driver:** Verify the L298N logic supply configuration and regulator jumper. Remove the ENA and ENB enable jumpers before wiring PWM pins. Check each motor's stall current and that the combined current for each side is within the driver/module rating; if not, use an appropriately rated driver. Use an independent motor supply. Raise the wheels off the ground, have a physical power disconnect available, and start at low speed. Test direction first. The software inversion flags correct whole-side direction; a motor that opposes the other motor on the same side requires a physical polarity correction with power off.
- **Flame sensor:** Test with a suitable controlled non-flame source; the active-low assumption is configurable. Confirm the module's power rating and digital output voltage before connecting. A positive reading indicates flame-like infrared light, not proven fire.
- **Relay:** Confirm a 3.3 V-compatible control interface and whether its input is active-low or active-high. Keep COM/NO/NC disconnected during this dry relay test. A suitable hardware bias must keep the relay OFF during boot and shutdown before it controls any load.
- **Servo:** Use a separately rated regulated 5 V supply and common ground. Verify the servo accepts the 3.3 V signal. Test small angles without a binding nozzle linkage. Do not activate the pump.

These scripts are newly prepared tests based on the project's wiring plan. They have not been executed on the physical robot. An integrated fire detection and actuation controller is a later step; retain human approval for water discharge.

## References

- [Raspberry Pi documentation: hardware and GPIO](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html)
- [GPIO Zero: distance sensor](https://gpiozero.readthedocs.io/en/stable/api_input.html#distancesensor-hc-sr04)
- [GPIO Zero: output devices](https://gpiozero.readthedocs.io/en/stable/api_output.html)
- [GPIO Zero: pin factories](https://gpiozero.readthedocs.io/en/latest/api_pins.html)
