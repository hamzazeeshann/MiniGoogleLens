import cv2
import pytesseract
import numpy as np
import re
import webbrowser
from deep_translator import GoogleTranslator
from pyzbar.pyzbar import decode
import tkinter as tk
from tkinter import messagebox

def digitize_document(image_path):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (5, 5), 0)
    _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    kernel = np.ones((2, 2), np.uint8)
    thresh = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)
    custom_config = r'--oem 3 --psm 6'
    extracted_text = pytesseract.image_to_string(thresh, config=custom_config, lang='eng')
    # Resize image for display
    display_img = cv2.resize(thresh, (600, 400))
    cv2.imshow('Processed Image', display_img)
    
    print("Extracted Text:\n", extracted_text)
    return extracted_text, thresh

def translate_text(text, target_language='es'):
    translator = GoogleTranslator(target=target_language)
    translated_text = translator.translate(text)
    print(f"Translated Text ({target_language}):\n", translated_text)
    return translated_text


def detect_and_open_links(extracted_text, ask_open_links=None):
    url_pattern = r'(https?://[^\s]+)'
    found_links = re.findall(url_pattern, extracted_text)
    if not found_links:
        url_pattern_loose = r'(https?://(?:[^\s]|[\s])+?)(?=\s|$)'
        found_links_raw = re.findall(url_pattern_loose, extracted_text)
        found_links = [link.replace(" ", "").replace("\n", "") for link in found_links_raw]
    if found_links:
        print("\n🔗 Link(s) detected in the image:")
        for idx, link in enumerate(found_links, start=1):
            print(f"{idx}. {link}")
        # If a callback is provided, ask the user via UI
        if ask_open_links is not None:
            if ask_open_links(found_links):
                for link in found_links:
                    webbrowser.open(link)
                    print(f"Opening: {link}")
    return found_links

def scan_qr_code(image_path):
    img = cv2.imread(image_path)
    decoded_objects = decode(img)
    if not decoded_objects:
        print("No QR codes detected in the image.")
        return
    for obj in decoded_objects:
        qr_data = obj.data.decode('utf-8')
        print(f"\nQR Code detected!")
        print(f"Content: {qr_data}")
        url_pattern = r'(https?://[^\s]+)'
        found_links = re.findall(url_pattern, qr_data)
        if found_links:
            print("🔗 URL detected in QR code!")
            for idx, link in enumerate(found_links, start=1):
                print(f"{idx}. {link}")
            # Use Tkinter dialog instead of input
            root = tk.Tk()
            root.withdraw()
            response = messagebox.askyesno("Open QR Link?", "Would you like to open the detected link(s) in your browser?")
            root.destroy()
            if response:
                for link in found_links:
                    webbrowser.open(link)
                    print(f"Opening: {link}")
    return