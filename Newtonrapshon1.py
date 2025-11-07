import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
from sympy import symbols, diff, sympify, lambdify, sin, cos, tan, asin, acos, atan, sinh, cosh, tanh, sqrt, exp, log, Piecewise
import os
import platform
import subprocess

PRIMARY_BG = "#2c3e50"
SECONDARY_BG = "#34495e"
ACCENT_COLOR = "#1abc9c"
TEXT_COLOR = "#ecf0f1"
FONT = ("Segoe UI", 10)
LABEL_FONT = ("Segoe UI", 10, "bold")

class MetodoNewtonRaphson:
    def __init__(self, master):
        self.master = master
        self.setup_ui()
        self.backup_data = {}

    def setup_ui(self):
        frame = ttk.Frame(self.master, padding=20)
        frame.pack(expand=True, fill="both")

        ttk.Label(frame, text="Función f(x):", font=LABEL_FONT).grid(row=0, column=0, sticky="w")
        self.funcion_entry = ttk.Entry(frame, width=30, font=FONT)
        self.funcion_entry.grid(row=0, column=1, columnspan=2, sticky="ew")

   
        ttk.Label(frame, text="Valor inicial x0:", font=LABEL_FONT).grid(row=2, column=0, sticky="w")
        self.x0_entry = ttk.Entry(frame, font=FONT)
        self.x0_entry.grid(row=2, column=1, sticky="ew")

        ttk.Label(frame, text="Tolerancia:", font=LABEL_FONT).grid(row=3, column=0, sticky="w")
        self.tolerancia_entry = ttk.Entry(frame, font=FONT)
        self.tolerancia_entry.grid(row=3, column=1, sticky="ew")

        ttk.Label(frame, text="Iteraciones máximas:", font=LABEL_FONT).grid(row=4, column=0, sticky="w")
        self.iteraciones_entry = ttk.Entry(frame, font=FONT)
        self.iteraciones_entry.grid(row=4, column=1, sticky="ew")

        button_frame = ttk.Frame(frame)
        button_frame.grid(row=5, column=0, columnspan=3, pady=10, sticky="e")

        ttk.Button(button_frame, text="Calcular", command=self.calcular).pack(side="left", padx=(0, 10))
        ttk.Button(button_frame, text="Limpiar", command=self.limpiar).pack(side="left", padx=(0, 10))
        ttk.Button(button_frame, text="Regresar", command=self.restaurar).pack(side="left")

        self.resultado_text = tk.Text(frame, height=10, wrap="word", bg=SECONDARY_BG, fg=TEXT_COLOR, font=FONT, insertbackground=TEXT_COLOR, state="disabled")
        self.resultado_text.grid(row=6, column=0, columnspan=2, pady=10, sticky="nsew")

        self.tree = ttk.Treeview(frame, columns=("iter", "x", "fx", "dfx", "error"), show="headings", height=10)
        self.tree.grid(row=6, column=2, sticky="nsew", padx=(10, 0))
        for col in ("iter", "x", "fx", "dfx", "error"):
            self.tree.heading(col, text=col.capitalize())
            self.tree.column(col, width=80, anchor="center")

        self.canvas_frame = ttk.Frame(frame)
        self.canvas_frame.grid(row=7, column=0, columnspan=3, pady=10, sticky="nsew")

        frame.rowconfigure(6, weight=1)
        frame.rowconfigure(7, weight=2)
        frame.columnconfigure(1, weight=1)

    def validar_entradas(self):
        try:
            float(self.x0_entry.get())
            float(self.tolerancia_entry.get())
            int(self.iteraciones_entry.get())
            sympify(self.funcion_entry.get())
        except Exception:
            messagebox.showerror("Error", "Por favor, ingrese valores válidos.")
            return False
        return True

    def calcular(self):
        if not self.validar_entradas():
            return

        try:
            f_str = self.funcion_entry.get()
            x0 = float(self.x0_entry.get())
            tol = float(self.tolerancia_entry.get())
            max_iter = int(self.iteraciones_entry.get())

            x_sym = symbols('x')
            f_expr = sympify(f_str)
            f_prime_expr = diff(f_expr, x_sym)

            f = lambdify(x_sym, f_expr, modules=['numpy'])
            f_prime = lambdify(x_sym, f_prime_expr, modules=['numpy'])

            if f_prime(x0) == 0:
                messagebox.showerror("Error", "La derivada es cero en el valor inicial. No se puede continuar.")
                return

            iteraciones = 0
            x = x0
            convergencia = False
            resultados = f"Primera derivada simbólica f'(x):\n  {f_prime_expr}\n\n"

            for row in self.tree.get_children():
                self.tree.delete(row)

            while iteraciones < max_iter:
                fx = f(x)
                dfx = f_prime(x)

                if dfx == 0:
                    resultados += "La derivada se volvió cero durante la iteración. No se puede continuar.\n"
                    break

                x_new = x - fx / dfx
                error = abs((x_new - x) / x_new) if x_new != 0 else abs(x_new - x)

                resultados += f"Iteración {iteraciones + 1}:\n"
                resultados += f"  x = {x:.6f}\n"
                resultados += f"  f(x) = {fx:.6f}\n"
                resultados += f"  f'(x) = {dfx:.6f}\n"
                resultados += f"  Error = {error:.6f}\n\n"

                self.tree.insert("", "end", values=(iteraciones + 1, f"{x:.6f}", f"{fx:.6f}", f"{dfx:.6f}", f"{error:.6f}"))

                if error < tol:
                    convergencia = True
                    break

                x = x_new
                iteraciones += 1

            if convergencia:
                resultados += f"Raíz aproximada: {x:.6f}"
                self.graficar(f, f_prime, x0, raiz=x)
            else:
                resultados += "No se encontró una raíz con la tolerancia dada después de las iteraciones máximas."
                self.graficar(f, f_prime, x0, raiz=None)

            self.backup_data = {
                "funcion": f_str,
                "x0": x0,
                "tol": tol,
                "iteraciones": max_iter,
                "resultado_text": resultados,
                "tree": [self.tree.item(item)["values"] for item in self.tree.get_children()],
                "graficar": (f, f_prime, x0, x)
            }

            self.resultado_text.config(state="normal")
            self.resultado_text.delete("1.0", tk.END)
            self.resultado_text.insert(tk.END, resultados)
            self.resultado_text.config(state="disabled")

        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error: {str(e)}")

    def graficar(self, f, f_prime, x0, raiz=None):
        for widget in self.canvas_frame.winfo_children():
            widget.destroy()

        x_vals = np.linspace(x0 - 10, x0 + 10, 400)
        y_vals_f = f(x_vals)
        y_vals_fp = f_prime(x_vals)

        fig, ax = plt.subplots(figsize=(6, 4), dpi=100)
        ax.plot(x_vals, y_vals_f, label="f(x)", color="cyan", linewidth=2)
        ax.plot(x_vals, y_vals_fp, label="f'(x)", color="magenta", linestyle="--", linewidth=2)

        ax.axhline(0, color='white', linewidth=1.2)
        ax.axvline(0, color='white', linewidth=1.2)

        if raiz is not None:
            ax.plot(raiz, f(raiz), 'ro', label="Raíz")
            ax.annotate("Raíz", xy=(raiz, f(raiz)), xytext=(raiz, f(raiz) + 1),
                        arrowprops=dict(facecolor='white', shrink=0.05),
                        color='white', fontsize=9)

        ax.set_title("Gráfica de f(x) y su derivada f'(x)", color=TEXT_COLOR)
        ax.set_xlabel("x")
        ax.set_ylabel("f(x)")
        ax.set_ylim(min(y_vals_f) - 1, max(y_vals_f) + 1)
        ax.legend()
        ax.grid(True, linestyle='--', color='gray', alpha=0.5)
        fig.patch.set_facecolor(PRIMARY_BG)
        ax.set_facecolor(SECONDARY_BG)
        ax.tick_params(colors=TEXT_COLOR)
        ax.spines['bottom'].set_color('white')
        ax.spines['top'].set_color('white')
        ax.spines['right'].set_color('white')
        ax.spines['left'].set_color('white')

        canvas = FigureCanvasTkAgg(fig, master=self.canvas_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def limpiar(self):
        self.funcion_entry.delete(0, tk.END)
        self.x0_entry.delete(0, tk.END)
        self.tolerancia_entry.delete(0, tk.END)
        self.iteraciones_entry.delete(0, tk.END)

        self.resultado_text.config(state="normal")
        self.resultado_text.delete("1.0", tk.END)
        self.resultado_text.config(state="disabled")

        for row in self.tree.get_children():
            self.tree.delete(row)

        for widget in self.canvas_frame.winfo_children():
            widget.destroy()

    def restaurar(self):
        if not self.backup_data:
            messagebox.showinfo("Información", "No hay datos de respaldo para restaurar.")
            return

        self.funcion_entry.delete(0, tk.END)
        self.funcion_entry.insert(0, self.backup_data["funcion"])

        self.x0_entry.delete(0, tk.END)
        self.x0_entry.insert(0, self.backup_data["x0"])

        self.tolerancia_entry.delete(0, tk.END)
        self.tolerancia_entry.insert(0, self.backup_data["tol"])

        self.iteraciones_entry.delete(0, tk.END)
        self.iteraciones_entry.insert(0, self.backup_data["iteraciones"])

        self.resultado_text.config(state="normal")
        self.resultado_text.delete("1.0", tk.END)
        self.resultado_text.insert(tk.END, self.backup_data["resultado_text"])
        self.resultado_text.config(state="disabled")

        for row in self.tree.get_children():
            self.tree.delete(row)

        for values in self.backup_data["tree"]:
            self.tree.insert("", "end", values=values)

        f, f_prime, x0, raiz = self.backup_data["graficar"]
        self.graficar(f, f_prime, x0, raiz=raiz)

class App:
    def __init__(self, root):
        root.title("Método Newton-Raphson")
        root.geometry("900x700")
        root.configure(bg=PRIMARY_BG)

        style = ttk.Style()
        style.theme_use("clam")

        style.configure("TFrame", background=PRIMARY_BG)
        style.configure("TLabel", background=PRIMARY_BG, foreground=TEXT_COLOR)
        style.configure("TButton", background=ACCENT_COLOR, foreground=TEXT_COLOR, font=FONT)
        style.map("TButton", background=[("active", "#16a085")])

        main_frame = ttk.Frame(root)
        main_frame.pack(expand=True, fill="both")

        self.newton_gui = MetodoNewtonRaphson(main_frame)

if __name__ == '__main__':
    root = tk.Tk()
    app = App(root)
    root.mainloop()
