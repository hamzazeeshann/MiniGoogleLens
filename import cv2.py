import cv2
import numpy as np
import torch
from ultralytics import YOLO
import sys
import webbrowser
import tkinter as tk
from tkinter import messagebox
import time
import os

def main():
    try:
        print("Loading YOLO model...")
        model = YOLO("yolov8n.pt")
        print("YOLO model loaded successfully!")
    except Exception as e:
        print(f"Error loading YOLO model: {e}")
        sys.exit(1)

    print("Initializing webcam...")
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open webcam. Please check your camera connection.")
        sys.exit(1)

    print("Webcam initialized successfully!")
    print("Hold 's' to search for detected objects (excluding people). Press 'q' to quit.")
    
    # Create Tkinter root but keep it hidden
    root = tk.Tk()
    root.withdraw()
    
    window_name = "Object Detection (Hold 's' to detect | Press 'q' to quit)"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    
    last_person_detection_time = 0
    person_report_interval = 3
    spam_class = 'person'
    
    detection_active = True  # Flag to control detection process
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Failed to capture frame from webcam.")
            break
            
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break

        # Only perform detection when 's' is pressed and detection is active
        if key == ord('s') and detection_active:
            results = model(frame)
            detected_objects = {}

            if len(results) > 0:
                result = results[0]
                boxes = result.boxes.cpu().numpy()

                for box in boxes:
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    confidence = float(box.conf[0])
                    class_id = int(box.cls[0])
                    class_name = result.names[class_id]

                    if confidence > 0.5:
                        if class_name in detected_objects:
                            if confidence > detected_objects[class_name]:
                                detected_objects[class_name] = confidence
                        else:
                            detected_objects[class_name] = confidence

                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    label = f"{class_name}: {confidence:.2f}"
                    cv2.putText(frame, label, (x1, y1 - 10),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

            current_time = time.time()
            for obj_name, conf in detected_objects.items():
                if obj_name == spam_class:
                    if current_time - last_person_detection_time > person_report_interval:
                        print(f"Detected {obj_name} (confidence: {conf:.2f}) - ignoring as requested")
                        last_person_detection_time = current_time
                else:
                    detection_message = f"Detected: {obj_name} (Confidence: {conf:.2f})"
                    print(detection_message)
                    
                    # Temporarily pause detection while showing dialog
                    detection_active = False
                    
                    response = messagebox.askyesno("Object Detected",
                                                  f"{detection_message}\nDo you want to search the web for it?")
                    if response:
                        try:
                            print(f"Opening browser to search for '{obj_name}'...")
                            open_default_browser_search(obj_name)
                        except Exception as e:
                            print(f"Error opening browser: {e}")
                    
                    # Resume detection
                    detection_active = True
                    # Break to prevent multiple dialog boxes at once
                    break

        cv2.imshow(window_name, frame)

    cap.release()
    cv2.destroyAllWindows()
    root.destroy()
    print("Application closed")

def open_default_browser_search(query):
    """Use the default browser with the user's session already logged in"""
    search_url = f"https://www.google.com/search?q={query}"
    webbrowser.open(search_url)
    print("Browser opened with default browser. You can continue detection.")

if __name__ == "__main__":
    main()