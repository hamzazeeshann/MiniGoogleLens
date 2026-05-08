# Project Description
Mini Google Lens is a Python desktop app that combines OCR, translation, QR scanning, and YOLOv8 object detection in a single workflow. It can process still images for text, translate extracted content, detect links and open them, scan QR codes, and use a webcam feed to identify objects and search them on Google.

# How It Works
The UI lets you choose a task. For OCR, it preprocesses the selected image, extracts text with Tesseract, and optionally opens detected links. For translation, it sends the extracted text to GoogleTranslator. For QR, it decodes the image and offers to open any URL. For camera search, the YOLOv8 model runs on webcam frames; pressing the detect key captures the most confident non-person class and opens a Google search for it in your default browser.

# Tech Stack
Python, Tkinter, YOLOv8 (Ultralytics), OpenCV, Pillow, pytesseract, deep-translator, pyzbar, numpy, and the standard library webbrowser module.

# Setup Instructions
Use Python 3.9+ and install dependencies into your system interpreter.

```
pip install ultralytics opencv-python pillow pytesseract deep-translator pyzbar numpy
```

Ensure the YOLOv8 model file yolov8n.pt is present in the project directory.

Install the Tesseract OCR engine and make sure it is available on PATH so pytesseract can call it.

# Usage
Run the UI entry point and follow the on-screen prompts to choose OCR, translation, QR scanning, or camera search. For webcam detection, hold the detect key to run inference and press q to quit.

```
python ui.py
```
