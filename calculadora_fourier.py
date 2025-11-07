import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from tkinter import ttk, messagebox
from sympy.parsing.sympy_parser import (
    parse_expr, 
    standard_transformations, 
    implicit_multiplication_application,
    split_symbols_custom, 
    implicit_multiplication
)
import re

# Configuración para mejor manejo de expresiones
transformations = (standard_transformations + 
                  (implicit_multiplication_application, split_symbols_custom, implicit_multiplication))

class CalculadoraFourier:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora de Series de Fourier")
        self.root.geometry("1200x800")
        
        # Variables
        self.funcion_var = tk.StringVar()
        self.limite_inf_var = tk.StringVar(value="-pi")
        self.limite_sup_var = tk.StringVar(value="pi")
        
        # Configuración de estilo
        style = ttk.Style()
        style.configure('TFrame', background='#f0f0f0')
        style.configure('TLabel', background='#f0f0f0', font=('Arial', 10))
        style.configure('TButton', font=('Arial', 10, 'bold'))
        
        # Crear widgets
        self.crear_interfaz()
    
    def crear_interfaz(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Frame de entrada de datos
        input_frame = ttk.LabelFrame(main_frame, text="Entrada de Datos", padding="10")
        input_frame.pack(fill=tk.X, pady=5)
        
        # Función
        ttk.Label(input_frame, text="Función f(x) = ").grid(row=0, column=0, sticky=tk.W, pady=5)
        funcion_entry = ttk.Entry(input_frame, textvariable=self.funcion_var, width=50)
        funcion_entry.grid(row=0, column=1, columnspan=3, padx=5, pady=5, sticky=tk.W)
        
        # Límites
        ttk.Label(input_frame, text="Límite inferior (a) = ").grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Entry(input_frame, textvariable=self.limite_inf_var, width=20).grid(row=1, column=1, sticky=tk.W, padx=5, pady=5)
        
        ttk.Label(input_frame, text="Límite superior (b) = ").grid(row=1, column=2, sticky=tk.W, pady=5)
        ttk.Entry(input_frame, textvariable=self.limite_sup_var, width=20).grid(row=1, column=3, sticky=tk.W, padx=5, pady=5)
        
        # Botones
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=10)
        
        ttk.Button(btn_frame, text="Calcular Coeficientes de Fourier", command=self.calcular_serie).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar).pack(side=tk.LEFT, padx=5)
        
        # Botón de graficar (se habilitará después de calcular)
        self.boton_graficar = ttk.Button(btn_frame, text="Graficar", command=self.graficar, state=tk.DISABLED)
        self.boton_graficar.pack(side=tk.LEFT, padx=5)
        
        # Frame para resultados
        result_frame = ttk.LabelFrame(main_frame, text="Resultados", padding="10")
        result_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Pestañas para resultados
        self.notebook = ttk.Notebook(result_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Pestaña de resultados
        self.tab_resultados = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_resultados, text="Cálculos")
        
        # Área de texto para mostrar resultados
        self.text_resultados = tk.Text(self.tab_resultados, wrap=tk.WORD, font=('Consolas', 10))
        scrollbar = ttk.Scrollbar(self.tab_resultados, orient="vertical", command=self.text_resultados.yview)
        self.text_resultados.configure(yscrollcommand=scrollbar.set)
        
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.text_resultados.pack(fill=tk.BOTH, expand=True)
        
        # Pestaña de gráfica
        self.tab_grafica = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_grafica, text="Gráfica")
        
        # Configurar la gráfica
        self.fig = Figure(figsize=(8, 4), dpi=100)
        self.ax = self.fig.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.tab_grafica)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Mostrar ejemplos
        self.mostrar_ejemplos()
    
    def mostrar_ejemplos(self):
        ejemplos = [
            "Onda cuadrada: piecewise((1, (x > -pi) & (x < 0)), (-1, (x > 0) & (x < pi)))",
            "Diente de sierra: x/pi",
            "Triangular: (pi - abs(x))/pi",
            "Seno: sin(x)",
            "Cuadrática: x**2",
            "Exponencial: exp(x)",
            "Logarítmica: log(x + pi + 1)",
            "Trigonométrica: sin(x) + cos(2*x)"
        ]
        
        self.text_resultados.insert(tk.END, "Ejemplos de funciones que puedes usar (copia y pega):\n\n")
        for ejemplo in ejemplos:
            self.text_resultados.insert(tk.END, f"• {ejemplo}\n")
        self.text_resultados.insert(tk.END, "\n" + "="*80 + "\n\n")
    
    def parsear_funcion(self, func_str):
        try:
            x = sp.Symbol('x')
            # Reemplazar notaciones comunes
            func_str = func_str.strip()
            func_str = func_str.replace('^', '**')
            
            # Manejar funciones a trozos
            if 'piecewise' in func_str.lower():
                # Crear un entorno seguro para eval
                safe_dict = {
                    'x': x, 
                    'pi': sp.pi,
                    'e': sp.E,
                    'Piecewise': sp.Piecewise,
                    'And': sp.And,
                    'sin': sp.sin, 'cos': sp.cos, 'tan': sp.tan,
                    'asin': sp.asin, 'acos': sp.acos, 'atan': sp.atan,
                    'sinh': sp.sinh, 'cosh': sp.cosh, 'tanh': sp.tanh,
                    'exp': sp.exp, 'log': sp.log, 'sqrt': sp.sqrt,
                    'abs': sp.Abs, 'sign': sp.sign
                }
                # Evaluar de forma segura
                return eval(func_str, {'__builtins__': None}, safe_dict)
            else:
                # Reemplazar notaciones como 2x por 2*x
                func_str = re.sub(r'(\d+)([a-zA-Z])', r'\1*\2', func_str)
                # Reemplazar )( por )*( para multiplicación implícita
                func_str = func_str.replace(')(', ')*(')
                # Reemplazar x( por x*( para multiplicación implícita
                func_str = re.sub(r'(\d|x)\(', r'\1*(', func_str)
                
                return parse_expr(func_str, transformations=transformations, 
                                local_dict={'x': x, 'pi': sp.pi, 'e': sp.E})
                
        except Exception as e:
            error_msg = f"Error al interpretar la función:\n{str(e)}\n\n"
            error_msg += "Asegúrate de que la función esté escrita correctamente.\n"
            error_msg += "Ejemplos válidos:\n"
            error_msg += "• 2*x + 3\n"
            error_msg += "• sin(x) + cos(2*x)\n"
            error_msg += "• piecewise((1, x > 0), (-1, x <= 0))\n"
            messagebox.showerror("Error en la función", error_msg)
            return None
    
    def calcular_serie(self):
        try:
            # Obtener y validar valores de la interfaz
            f_str = self.funcion_var.get().strip()
            if not f_str:
                messagebox.showwarning("Advertencia", "Por favor ingresa una función")
                return
                
            try:
                a = float(sp.sympify(self.limite_inf_var.get()).evalf())
                b = float(sp.sympify(self.limite_sup_var.get()).evalf())
                if a >= b:
                    raise ValueError("El límite inferior debe ser menor que el límite superior")
                P = b - a  # Período = b - a
            except Exception as e:
                messagebox.showerror("Error", f"Error en los límites: {str(e)}")
                return
            
            # Parsear la función
            f = self.parsear_funcion(f_str)
            if f is None:
                return
            
            x = sp.Symbol('x')
            self.text_resultados.delete(1.0, tk.END)
            self.text_resultados.insert(tk.END, "=== CÁLCULO DE LOS COEFICIENTES DE FOURIER ===\n\n")
            self.text_resultados.insert(tk.END, f"Intervalo: [{a}, {b}], Período (P) = {P}\n\n")
            
            # 1. Calcular a0
            self.text_resultados.insert(tk.END, "PASO 1: Calcular el término constante a₀\n")
            self.text_resultados.insert(tk.END, "a₀ = (1/P) * ∫[f(x)]dx desde a hasta b\n")
            self.text_resultados.insert(tk.END, f"a₀ = (1/{P}) * ∫[{sp.pretty(f)}]dx desde {a} hasta {b}\n")
            
            try:
                a0_integral = sp.integrate(f, (x, a, b))
                a0 = (1/P) * a0_integral
                
                self.text_resultados.insert(tk.END, f"a₀ = (1/{P}) * [{sp.latex(sp.Integral(f, (x, a, b)))}]\n")
                self.text_resultados.insert(tk.END, f"a₀ = (1/{P}) * [{sp.latex(a0_integral.simplify())}]\n")
                self.text_resultados.insert(tk.END, f"a₀ = {sp.latex(a0.simplify().evalf(4))}\n\n")
                
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo calcular a₀: {str(e)}")
                return
            
            # 2. Calcular coeficientes an
            self.text_resultados.insert(tk.END, "\nPASO 2: Calcular los coeficientes aₙ\n")
            self.text_resultados.insert(tk.END, "aₙ = (2/P) * ∫[f(x)*cos(2πnx/P)]dx desde a hasta b\n\n")
            
            # Calcular 5 términos por defecto
            n_terminos = 5
            an_terms = []
            
            for n in range(1, n_terminos + 1):
                try:
                    an_integrand = f * sp.cos(2*sp.pi*n*x/P)
                    an_integral = sp.integrate(an_integrand, (x, a, b))
                    an = (2/P) * an_integral
                    an_terms.append(an)
                    
                    self.text_resultados.insert(tk.END, f"Para n = {n}:\n")
                    self.text_resultados.insert(tk.END, f"a_{n} = (2/{P}) * ∫[{sp.pretty(f)} * cos(2π*{n}*x/{P})]dx\n")
                    self.text_resultados.insert(tk.END, f"a_{n} = (2/{P}) * [{sp.latex(sp.Integral(an_integrand, (x, a, b)))}]\n")
                    self.text_resultados.insert(tk.END, f"a_{n} = {sp.latex(an.simplify().evalf(4))}\n\n")
                    
                except Exception as e:
                    self.text_resultados.insert(tk.END, f"Error calculando a_{n}: {str(e)}\n\n")
                    an_terms.append(sp.S(0))
            
            # 3. Calcular coeficientes bn
            self.text_resultados.insert(tk.END, "\nPASO 3: Calcular los coeficientes bₙ\n")
            self.text_resultados.insert(tk.END, "bₙ = (2/P) * ∫[f(x)*sin(2πnx/P)]dx desde a hasta b\n\n")
            
            bn_terms = []
            for n in range(1, n_terminos + 1):
                try:
                    bn_integrand = f * sp.sin(2*sp.pi*n*x/P)
                    bn_integral = sp.integrate(bn_integrand, (x, a, b))
                    bn = (2/P) * bn_integral
                    bn_terms.append(bn)
                    
                    self.text_resultados.insert(tk.END, f"Para n = {n}:\n")
                    self.text_resultados.insert(tk.END, f"b_{n} = (2/{P}) * ∫[{sp.pretty(f)} * sin(2π*{n}*x/{P})]dx\n")
                    self.text_resultados.insert(tk.END, f"b_{n} = (2/{P}) * [{sp.latex(sp.Integral(bn_integrand, (x, a, b)))}]\n")
                    self.text_resultados.insert(tk.END, f"b_{n} = {sp.latex(bn.simplify().evalf(4))}\n\n")
                    
                except Exception as e:
                    self.text_resultados.insert(tk.END, f"Error calculando b_{n}: {str(e)}\n\n")
                    bn_terms.append(sp.S(0))
            
            # Mostrar resumen de coeficientes
            self.text_resultados.insert(tk.END, "\nRESUMEN DE COEFICIENTES:\n")
            self.text_resultados.insert(tk.END, f"a₀ = {sp.latex(a0.simplify().evalf(4))}\n")
            for n in range(n_terminos):
                self.text_resultados.insert(tk.END, f"a_{n+1} = {sp.latex(an_terms[n].simplify().evalf(4))}  |  ")
                self.text_resultados.insert(tk.END, f"b_{n+1} = {sp.latex(bn_terms[n].simplify().evalf(4))}\n")
            
            # Guardar los resultados para graficar
            self.funcion = f
            self.limites = (a, b)
            self.periodo = P
            self.coeficientes = (a0, an_terms, bn_terms)
            
            # Habilitar el botón de graficar
            self.boton_graficar.config(state=tk.NORMAL)
            
        except Exception as e:
            error_msg = f"Error en el cálculo de los coeficientes de Fourier:\n{str(e)}\n\n"
            error_msg += "Posibles causas:\n"
            error_msg += "1. La función no está definida en todo el intervalo\n"
            error_msg += "2. La integral no converge\n"
            error_msg += "3. Hay un error en la sintaxis de la función\n"
            error_msg += "\nIntenta con otra función o verifica los límites de integración."
            messagebox.showerror("Error en el cálculo", error_msg)
    
    def graficar(self):
        try:
            if not hasattr(self, 'funcion') or not hasattr(self, 'coeficientes'):
                messagebox.showwarning("Advertencia", "Primero calcule los coeficientes de Fourier")
                return
            
            x = sp.Symbol('x')
            a, b = self.limites
            P = self.periodo
            a0, an_terms, bn_terms = self.coeficientes
            n_terminos = len(an_terms)
            
            # Construir la serie de Fourier manualmente
            serie = a0/2
            for n in range(n_terminos):
                serie += an_terms[n] * sp.cos(2*sp.pi*(n+1)*x/P) + bn_terms[n] * sp.sin(2*sp.pi*(n+1)*x/P)
            
            # Crear un rango de valores para x (un poco más allá de los límites para mejor visualización)
            x_min = a - P/2
            x_max = b + P/2
            x_vals = np.linspace(x_min, x_max, 1000)
            
            # Evaluar la función original
            f_lambdify = sp.lambdify(x, self.funcion, 'numpy')
            f_vals = np.array([f_lambdify(x_val) if a <= x_val <= b else np.nan for x_val in x_vals])
            
            # Evaluar la serie de Fourier
            sf_lambdify = sp.lambdify(x, serie, 'numpy')
            sf_vals = sf_lambdify(x_vals)
            
            # Crear una nueva figura para la gráfica
            fig, ax = plt.subplots(figsize=(10, 6))
            
            # Graficar la función original (solo en el intervalo [a, b])
            mask = ~np.isnan(f_vals)
            ax.plot(x_vals[mask], f_vals[mask], 'b-', label='Función original', linewidth=2)
            
            # Graficar la serie de Fourier
            ax.plot(x_vals, sf_vals, 'r--', label=f'Serie de Fourier ({n_terminos} términos)', linewidth=1.5)
            
            # Configurar la gráfica
            ax.set_xlabel('x')
            ax.set_ylabel('f(x)')
            ax.set_title('Aproximación por Series de Fourier')
            ax.legend()
            ax.grid(True, linestyle='--', alpha=0.7)
            
            # Resaltar el intervalo original
            ax.axvline(x=a, color='g', linestyle=':', alpha=0.7, label=f'Intervalo: [{a}, {b}]')
            ax.axvline(x=b, color='g', linestyle=':', alpha=0.7)
            
            # Ajustar los límites del eje y para mejor visualización
            y_min = min(np.nanmin(f_vals), np.nanmin(sf_vals))
            y_max = max(np.nanmax(f_vals), np.nanmax(sf_vals))
            y_range = y_max - y_min
            ax.set_ylim(y_min - 0.1*y_range, y_max + 0.1*y_range)
            
            # Mostrar la gráfica en una ventana emergente
            plt.tight_layout()
            plt.show()
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al graficar: {str(e)}")
    
    def limpiar(self):
        self.funcion_var.set("")
        self.limite_inf_var.set("-pi")
        self.limite_sup_var.set("pi")
        self.text_resultados.delete(1.0, tk.END)
        self.boton_graficar.config(state=tk.DISABLED)
        
        # Limpiar la figura si existe
        if hasattr(self, 'fig'):
            self.ax.clear()
            self.canvas.draw()
        
        # Mostrar ejemplos de nuevo
        self.mostrar_ejemplos()

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculadoraFourier(root)
    root.mainloop()
