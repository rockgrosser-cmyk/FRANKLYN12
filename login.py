
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk

# -----------------------
# Datos de usuarios
# -----------------------
usuarios = {
    "upc": {"password": "upc123", "rol": "UPC"},
    "usuario": {"password": "user123", "rol": "Normal"},
    "admin": {"password": "admin123", "rol": "Administrador"}
}

# -----------------------
# Funciones
# -----------------------
def validar_login():
    usuario = entry_usuario.get().strip()
    contrasena = entry_contrasena.get().strip()
    
    if usuario in usuarios and usuarios[usuario]["password"] == contrasena:
        rol = usuarios[usuario]["rol"]
        messagebox.showinfo("Inicio de sesión", f"Bienvenido, {rol}")
        ventana.withdraw()  # Oculta la ventana principal
        abrir_panel(rol)
    else:
        lbl_error.config(text="⚠️ Usuario o contraseña incorrectos", fg="red")

def abrir_panel(rol):
    nueva = tk.Toplevel()
    nueva.title(f"Panel {rol}")
    nueva.geometry("800x500")
    nueva.configure(bg="white")
    
    if rol == "UPC":
        tk.Label(nueva, text="👩‍🎓 Panel de Usuario UPC", font=("Arial Black", 20), bg="white", fg="#E53935").pack(pady=50)
    elif rol == "Normal":
        tk.Label(nueva, text="👤 Panel de Usuario Normal", font=("Arial Black", 20), bg="white", fg="#007ACC").pack(pady=50)
    elif rol == "Administrador":
        tk.Label(nueva, text="🛠️ Panel del Administrador", font=("Arial Black", 20), bg="white", fg="#43A047").pack(pady=50)
    
    tk.Button(nueva, text="Cerrar sesión", font=("Arial", 12), command=lambda: cerrar_sesion(nueva)).pack(pady=20)

def cerrar_sesion(ventana_hija):
    ventana_hija.destroy()
    ventana.deiconify()  # Muestra de nuevo el login

# -----------------------
# Ventana principal
# -----------------------
ventana = tk.Tk()
ventana.title("Inicio de Sesión")
ventana.state('zoomed')
ventana.configure(bg="#E0E1E2")

# Línea blanca superior
barra = tk.Frame(ventana, bg="white", height=120)
barra.pack(fill="x", pady=0)
barra.pack_propagate(False)

# Logo de la Piloto
Logo = tk.Frame(barra, bg="white")
Logo.pack(side=tk.LEFT, padx=(30, 0))

try:
    imagen_pil_izq = Image.open("Piloto.png").resize((250, 110))
    imagen_tk_izq = ImageTk.PhotoImage(imagen_pil_izq)
    btn_logo_izq = tk.Button(Logo, image=imagen_tk_izq, bd=0, bg="white", activebackground="white", cursor="hand2")
    btn_logo_izq.image = imagen_tk_izq
    btn_logo_izq.pack(side=tk.LEFT, padx=10)
except Exception as e:
    print(f"⚠️ Error al cargar la imagen izquierda: {e}")

# Título del proyecto
titulo = tk.Label(
    barra,
    text="BASE DE DATOS PS SOSTENIBILIDAD\nTERRITORIAL GIRARDOT 2025",
    font=("Arial Black", 24, "bold"),
    fg="#000000",
    bg="white"
)
titulo.pack(side=tk.LEFT, expand=True)

# Línea roja
barra_menu = tk.Frame(ventana, bg="#E53935", height=50)
barra_menu.pack(fill="x")

# Línea negra
linea_negra = tk.Frame(ventana, bg="#1B1B1B", height=20)
linea_negra.pack(fill="x")

# -----------------------
# Contenedor del login
# -----------------------
frame_login = tk.Frame(ventana, bg="white", bd=2, relief="flat")
frame_login.place(relx=0.5, rely=0.6, anchor="center", width=420, height=520)

#linea en el login
barra_menu = tk.Frame(frame_login, bg="#5486A3", height=20)
barra_menu.pack(fill="x")

# Logo central
try:
    logo = Image.open("Login.png").resize((150, 100))
    logo_tk = ImageTk.PhotoImage(logo)
    lbl_logo = tk.Label(frame_login, image=logo_tk, bg="white")
    lbl_logo.image = logo_tk
    lbl_logo.pack(pady=(20, 0))
except:
    lbl_logo = tk.Label(frame_login, text="🔐", font=("Arial", 50, "bold"), bg="white", fg="#007ACC")
    lbl_logo.pack(pady=(20, 0))

# -----------------------
# Título
# -----------------------
lbl_titulo = tk.Label(frame_login, text="Bienvenido", font=("Arial Black", 20), bg="white", fg="#333")
lbl_titulo.pack(pady=(5, 20))

# -----------------------
# Campo usuario
# -----------------------
lbl_usuario = tk.Label(frame_login, text="Usuario", font=("Arial", 10), bg="white", anchor="w")
lbl_usuario.pack(fill="x", padx=40)
entry_usuario = ttk.Entry(frame_login, font=("Arial", 12))
entry_usuario.pack(fill="x", padx=40, pady=5)

# -----------------------
# Campo contraseña
# -----------------------
lbl_contra = tk.Label(frame_login, text="Contraseña", font=("Arial", 10), bg="white", anchor="w")
lbl_contra.pack(fill="x", padx=40)
entry_contrasena = ttk.Entry(frame_login, font=("Arial", 12), show="•")
entry_contrasena.pack(fill="x", padx=40, pady=5)

# -----------------------
# Etiqueta de error
# -----------------------
lbl_error = tk.Label(frame_login, text="", bg="white", font=("Arial", 9))
lbl_error.pack(pady=(5, 0))

# -----------------------
# Botón de inicio
# -----------------------
btn_iniciar = tk.Button(
    frame_login,
    text="Iniciar Sesión",
    font=("Arial", 12, "bold"),
    bg="#00BFA6",
    fg="white",
    bd=0,
    relief="flat",
    height=2,
    cursor="hand2",
    command=validar_login
)
btn_iniciar.pack(fill="x", padx=40, pady=(20, 10))

# -----------------------
# Enlaces de texto
# -----------------------
lbl_links = tk.Label(
    frame_login,
    text="Términos y Condiciones  •  Política de Privacidad",
    font=("Arial", 8),
    bg="white",
    fg="#777"
)
lbl_links.pack(side="bottom", pady=10)

ventana.mainloop()
