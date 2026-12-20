"""FireGuard AI Phase 2: camera-based fire detection.
Reconstructed from the Phase 2 report appendix, not the original Pi file.
HSV thresholds are provisional and require calibration. Vision only;
not a validated fire alarm or autonomous actuator controller.
On Raspberry Pi OS, install python3-picamera2, python3-opencv and python3-numpy.
Run in a graphical desktop: python3 computer_vision.py. Press q to quit.
"""

import cv2
import numpy as np
from picamera2 import Picamera2

picam2 = Picamera2()
config = picam2.create_preview_configuration(
    main={"size": (640, 480), "format": "RGB888"}
)
picam2.configure(config)
picam2.start()

# Provisional thresholds – confirm against the actual Pi script.
lower_fire = np.array([0, 120, 150])
upper_fire = np.array([35, 255, 255])
minimum_area = 500

try:
    while True:
        frame = picam2.capture_array()
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, lower_fire, upper_fire)
        contours, _ = cv2.findContours(mask, 0, 2)

        direction = "NO FIRE"
        if contours:
            largest = max(contours, key=cv2.contourArea)
            if cv2.contourArea(largest) > minimum_area:
                x, y, w, h = cv2.boundingRect(largest)
                center_x = x + w // 2

                if center_x < 213:
                    direction = "LEFT"
                elif center_x > 426:
                    direction = "RIGHT"
                else:
                    direction = "CENTER"

                cv2.rectangle(frame, (x, y), (x+w, y+h),
                              (0, 255, 0), 2)
                cv2.putText(frame, "fire:" + direction, (10, 30),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                            (0, 255, 0), 2)

        cv2.imshow("FireGuard Detection", frame)
        cv2.imshow("Fire Mask", mask)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
finally:
    picam2.stop()
    cv2.destroyAllWindows()
