import cv2
import numpy as np
import mss
from ultralytics import YOLO
import time
from tkinter import messagebox
import tkinter as tk

model = YOLO("yolov8n.pt")

monitor = {
    "top": 232,
    "left": 392,
    "width": 1318,
    "height": 666
}

print("8 seconds mein Star4Live pe camera full screen karo...")
time.sleep(8)

count = 0
start_time = time.time()

with mss.mss() as sct:
    while True:
        elapsed = time.time() - start_time
        if elapsed >= 120:
            break

        count += 1
        if count % 5 != 0:
            continue

        frame = np.array(sct.grab(monitor))
        frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)
        frame = cv2.resize(frame, (416, 416))

        results = model(frame, conf=0.3)
        vehicle_count = len(results[0].boxes)
        annotated = results[0].plot()

        cv2.putText(annotated, f"Vehicles: {vehicle_count}",
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0, 255, 0), 2)

        cv2.imshow("FuelSense Detection", annotated)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cv2.destroyAllWindows()

root = tk.Tk()
root.withdraw()
messagebox.showinfo("FuelSense", "2 minute capture complete!\nDetection band ho gaya.")
root.destroy()