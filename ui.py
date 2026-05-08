import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog
from ocr_proj import digitize_document, translate_text, detect_and_open_links, scan_qr_code
from PIL import Image, ImageTk
import subprocess
import os

class OCRApp:
    def __init__(self, master):
        self.master = master
        master.title("Mini Google Lens")
        master.geometry("600x500")
        master.resizable(False, False)
        master.configure(bg="#f0f4f8")

        # Sidebar frame
        sidebar = tk.Frame(master, bg="#273c75", width=140, height=500)
        sidebar.pack(side="left", fill="y")

        # Logo
        try:
            logo_img = Image.open("D:/Uni work/2nd Sem/2nd Sem  LA/LA Project/Logo.png")
            logo_img = logo_img.resize((150, 150), Image.LANCZOS)
            self.logo_img = ImageTk.PhotoImage(logo_img)
            logo_label = tk.Label(sidebar, image=self.logo_img, bg="#273c75")
            logo_label.pack(pady=(30, 10))
        except Exception as e:
            logo_label = tk.Label(sidebar, text="🟦", font=("Segoe UI", 40), bg="#273c75", fg="white")
            logo_label.pack(pady=(30, 10))

        # Sidebar buttons with icons
        btn_style = {"font": ("Segoe UI", 11, "bold"), "bg": "#273c75", "fg": "white", "activebackground": "#40739e", "bd": 0, "anchor": "w", "relief": "flat", "highlightthickness": 0, "padx": 18, "width": 18}
        self.sidebar_buttons = []
        self.add_sidebar_button("📝  OCR", self.digitize_document, btn_style)
        self.add_sidebar_button("🌐  Translate", self.translate_document, btn_style)
        self.add_sidebar_button("🔄  OCR + Translate", self.digitize_and_translate_document, btn_style)
        self.add_sidebar_button("🔍  Scan QR", self.scan_qr_code, btn_style)
        self.add_sidebar_button("🎥  Search With Camera", self.search_with_camera, btn_style)

        # Main content frame
        self.content = tk.Frame(master, bg="#f0f4f8")
        self.content.pack(side="left", fill="both", expand=True)

        # Heading
        heading = tk.Label(self.content, text="Mini Google Lens", font=("Segoe UI", 24, "bold"), bg="#f0f4f8", fg="#273c75")
        heading.pack(pady=(30, 5))

        # Subheading
        subheading = tk.Label(self.content, text="Your AI-powered visual assistant", font=("Segoe UI", 12), bg="#f0f4f8", fg="#353b48")
        subheading.pack(pady=(0, 18))

        # Instructions
        self.instructions = tk.Label(self.content, text="Select an option from the left to get started.", font=("Segoe UI", 12), bg="#f0f4f8", fg="#353b48", wraplength=350, justify="center")
        self.instructions.pack(pady=(0, 10))

        # Status bar
        self.status_var = tk.StringVar(value="Ready.")
        status_bar = tk.Label(master, textvariable=self.status_var, bd=0, relief="flat", anchor="w", bg="#dff9fb", fg="#273c75", font=("Segoe UI", 10))
        status_bar.pack(side="bottom", fill="x")

    def add_sidebar_button(self, text, command, style):
        btn = tk.Button(self.master.children['!frame'], text=text, command=command, **style)
        btn.pack(pady=7, fill="x")
        btn.bind("<Enter>", lambda e: btn.config(bg="#487eb0"))
        btn.bind("<Leave>", lambda e: btn.config(bg="#273c75"))
        self.sidebar_buttons.append(btn)

    def set_status(self, text):
        self.status_var.set(text)
        self.master.update_idletasks()

    def digitize_document(self):
        self.set_status("Processing image for OCR...")
        image_path = self.get_image_path()
        if image_path:
            extracted_text, _ = digitize_document(image_path)
            links = detect_and_open_links(extracted_text, ask_open_links=self.ask_open_links_dialog)
            if not links:
                messagebox.showinfo("OCR Result", "Text extracted successfully. No links detected.")
        self.set_status("Ready.")

    def translate_document(self):
        self.set_status("Translating document...")
        image_path = self.get_image_path()
        if image_path:
            extracted_text, _ = digitize_document(image_path)
            target_language = self.get_target_language()
            if target_language:
                translated_text = translate_text(extracted_text, target_language)
                messagebox.showinfo("Translated Text", translated_text)
        self.set_status("Ready.")

    def digitize_and_translate_document(self):
        self.set_status("Digitizing and translating...")
        image_path = self.get_image_path()
        if image_path:
            extracted_text, _ = digitize_document(image_path)
            target_language = self.get_target_language()
            if target_language:
                translated_text = translate_text(extracted_text, target_language)
                detect_and_open_links(extracted_text, ask_open_links=self.ask_open_links_dialog)
                messagebox.showinfo("Translated Text", translated_text)
        self.set_status("Ready.")

    def ask_open_links_dialog(self, links):
        root = tk.Tk()
        root.withdraw()
        msg = "Link(s) detected:\n" + "\n".join(links) + "\n\nWould you like to open them in your browser?"
        result = messagebox.askyesno("Open Detected Link(s)?", msg)
        root.destroy()
        return result

    def scan_qr_code(self):
        self.set_status("Scanning for QR code...")
        image_path = self.get_image_path()
        if image_path:
            scan_qr_code(image_path)
        self.set_status("Ready.")

    def get_image_path(self):
        filetypes = [("Image files", "*.png *.jpg *.jpeg *.bmp *.tiff"), ("All files", "*.*")]
        return filedialog.askopenfilename(title="Select Image File", filetypes=filetypes)

    def get_target_language(self):
        return simpledialog.askstring("Target Language", "Enter target language code (e.g., 'es' for Spanish):")

    def search_with_camera(self):
        self.set_status("Launching object detection...")
        try:
            subprocess.run(["python", "import cv2.py"])
        except Exception as e:
            messagebox.showerror("Error", f"Could not launch object detection:\n{e}")
        self.set_status("Ready.")

if __name__ == "__main__":
    root = tk.Tk()
    app = OCRApp(root)
    root.mainloop()