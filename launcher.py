import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from PIL import Image, ImageTk
import sys
import os
import platform
import subprocess

from Newtonrapshon import App as NewtonApp
from ejercicios1 import BairstowApp

PRIMARY_BG = "#34495e"
ACCENT_COLOR = "#1abc9c"
TEXT_COLOR = "#ecf0f1"
FONT = ("Segoe UI", 12, "bold")

class LauncherApp:
    def __init__(self, root):
        self.root = root
        root.title("Métodos Numéricos - Launcher")
        root.geometry("500x400")
        root.configure(bg=PRIMARY_BG)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TButton", background=ACCENT_COLOR, foreground=TEXT_COLOR, font=FONT)
        style.map("TButton", background=[("active", "#16a085")])

        # Canvas para imagen de fondo
        self.canvas = tk.Canvas(root, width=500, height=400, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        # Imagen de fondo
        image_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Imagen de WhatsApp 2025-05-28 a las 22.46.54_0ad93dc0.jpg")
        try:
            self.bg_image = Image.open(image_path)
            self.bg_image = self.bg_image.resize((500, 400), Image.LANCZOS)
            self.bg_photo = ImageTk.PhotoImage(self.bg_image)
            self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")
        except Exception as e:
            print(f"Warning: No se pudo cargar la imagen de fondo: {e}")

        # Etiqueta y botones
        self.label = ttk.Label(root, text="Seleccione un método numérico", background=PRIMARY_BG, foreground=TEXT_COLOR, font=("Segoe UI", 16, "bold"))
        self.canvas.create_window(250, 80, window=self.label)

        self.btn_newton = ttk.Button(root, text="Método Newton-Raphson", command=self.launch_newton)
        self.canvas.create_window(250, 150, window=self.btn_newton, width=240, height=40)

        self.btn_bairstow = ttk.Button(root, text="Método de Bairstow", command=self.launch_bairstow)
        self.canvas.create_window(250, 220, window=self.btn_bairstow, width=200, height=40)

        self.btn_manual_google = ttk.Button(root, text="Ver Manual en Google", command=self.open_google_manual)
        self.canvas.create_window(250, 290, window=self.btn_manual_google, width=200, height=40)

    def launch_newton(self):
        try:
            newton_window = tk.Toplevel(self.root)
            NewtonApp(newton_window)
        except Exception as e:
            messagebox.showerror("Error", f"Error al lanzar Newton-Raphson: {e}")

    def launch_bairstow(self):
        try:
            bairstow_window = tk.Toplevel(self.root)
            BairstowApp(bairstow_window)
        except Exception as e:
            messagebox.showerror("Error", f"Error al lanzar Bairstow: {e}")

    def open_google_manual(self):
        try:
            # Detecta si estamos en un ejecutable PyInstaller
            if getattr(sys, 'frozen', False):
                base_path = sys._MEIPASS
            else:
                base_path = os.path.dirname(os.path.abspath(__file__))

            pdf_path = os.path.join(base_path, "Manual_de_usuario.pdf")

            if platform.system() == "Windows":
                os.startfile(pdf_path)
            elif platform.system() == "Darwin":  # macOS
                subprocess.call(["open", pdf_path])
            else:  # Linux
                subprocess.call(["xdg-open", pdf_path])
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir el manual: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = LauncherApp(root)
    root.mainloop()
