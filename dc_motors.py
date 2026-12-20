"""FireGuard: L298N two-channel, four-wheel bench test.

Remove ENA/ENB jumpers before connecting their GPIO signals.
Use a separately rated motor supply and check the paired-motor stall current.
Lift all wheels off the ground and keep the motor power disconnect accessible.
"""
from gpiozero import DigitalOutputDevice, PWMOutputDevice
from contextlib import ExitStack
from time import sleep

ENA, IN1, IN2 = 12, 17, 27
ENB, IN3, IN4 = 13, 22, 23

# Set a side to True if its wheels rotate backwards during the lifted test.
LEFT_REVERSED = False
RIGHT_REVERSED = False
SPEED = 0.45       # 45% PWM
TEST_SECONDS = 1

with ExitStack() as stack:
    ena = stack.enter_context(PWMOutputDevice(ENA, initial_value=0, frequency=100))
    enb = stack.enter_context(PWMOutputDevice(ENB, initial_value=0, frequency=100))
    in1 = stack.enter_context(DigitalOutputDevice(IN1, initial_value=False))
    in2 = stack.enter_context(DigitalOutputDevice(IN2, initial_value=False))
    in3 = stack.enter_context(DigitalOutputDevice(IN3, initial_value=False))
    in4 = stack.enter_context(DigitalOutputDevice(IN4, initial_value=False))

    def stop():
        ena.value = 0
        enb.value = 0
        for pin in (in1, in2, in3, in4):
            pin.off()

    def drive_side(enable, first, second, direction):
        if direction == 0:
            return
        first.value = direction > 0
        second.value = direction < 0
        enable.value = SPEED

    def move(left_direction, right_direction):
        stop()
        sleep(0.1)
        if LEFT_REVERSED:
            left_direction = -left_direction
        if RIGHT_REVERSED:
            right_direction = -right_direction
        drive_side(ena, in1, in2, left_direction)
        drive_side(enb, in3, in4, right_direction)

    try:
        while True:
            command = input(
                "f=forward, b=backward, l=left, r=right, s=stop, q=quit: "
            ).strip().lower()
            if command == "q":
                break
            commands = {
                "f": (1, 1), "b": (-1, -1),
                "l": (-1, 1), "r": (1, -1)
            }
            if command in commands:
                try:
                    print("Testing for one second...")
                    move(*commands[command])
                    sleep(TEST_SECONDS)
                finally:
                    stop()
                print("Stopped.")
            elif command == "s":
                stop()
            else:
                print("Invalid command.")
    except KeyboardInterrupt:
        print("\nMotor test stopped.")
    finally:
        stop()
