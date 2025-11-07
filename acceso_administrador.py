import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk

# ====== CONFIGURACIÓN VENTANA PRINCIPAL ======
ventana = tk.Tk()
ventana.title("Inicio de Sesión")
ventana.state('zoomed')
ventana.configure(bg="#F5F6F7")

# ====== BARRA SUPERIOR ======
barra = tk.Frame(ventana, bg="white", height=120)
barra.pack(fill="x", pady=0)
barra.pack_propagate(False)

# Logo izquierda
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

# Título superior
titulo_superior = tk.Label(
    barra,
    text="BASE DE DATOS PS SOSTENIBILIDAD\nTERRITORIAL GIRARDOT 2025",
    font=("Arial Black", 24, "bold"),
    fg="#000000",
    bg="white"
)
titulo_superior.pack(side=tk.LEFT, expand=True)

# ====== BARRA DE MENÚ SUPERIOR ======
barra_menu = tk.Frame(ventana, bg="#5486A3", height=80)
barra_menu.pack(fill="x")

# ====== SIDEBAR ======
sidebar = tk.Frame(ventana, bg="#5486A3", width=300)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)
# ====== CARGAR ICONOS ======
def cargar_icono(ruta, tamaño=(60, 60)):
    try:
        img = Image.open(ruta).resize(tamaño)
        return ImageTk.PhotoImage(img)
    except Exception as e:
        print(f"⚠️ No se pudo cargar el icono {ruta}: {e}")
        return None

# ====== FUNCIONES DE LOS BOTONES ======
def abrir_panel():
    messagebox.showinfo("Panel", "Aquí se mostrará el panel principal.")

def abrir_documentos():
    messagebox.showinfo("Documentos", "Aquí se abrirá la sección de documentos.")

def abrir_informacion_comunas():
    messagebox.showinfo("Información comunas", "Aquí se mostrará la información de las comunas.")

def abrir_verificar_usuarios():
    messagebox.showinfo("Verificar usuarios", "Aquí podrás verificar usuarios.")

# ====== OPCIONES DEL MENÚ LATERAL ======
opciones = [
    ("Panel", "icono_casa.png", abrir_panel),
    ("Documentos", "icono_documentos.png", abrir_documentos),
    ("Información comunas", "icono_informacion_comunas_2.png", abrir_informacion_comunas),
    ("Verificar usuarios", "icono_verificacion_2.png", abrir_verificar_usuarios),
]

# ====== CREACIÓN DE BOTONES CON HOVER ======
color_fondo = "#5486A3"
color_hover = "#6EA8C7"
color_activo = "#3E6E89"

for texto, ruta_icono, comando in opciones:
    frame_boton = tk.Frame(sidebar, bg=color_fondo, cursor="hand2")
    frame_boton.pack(pady=15, fill="x")

    # Función de clic
    def al_hacer_click(event, cmd=comando):
        cmd()

    # Efecto hover
    def al_entrar(event, fr=frame_boton):
        fr.configure(bg=color_hover)
        for widget in fr.winfo_children():
            widget.configure(bg=color_hover)

    def al_salir(event, fr=frame_boton):
        fr.configure(bg=color_fondo)
        for widget in fr.winfo_children():
            widget.configure(bg=color_fondo)

    frame_boton.bind("<Enter>", al_entrar)
    frame_boton.bind("<Leave>", al_salir)
    frame_boton.bind("<Button-1>", al_hacer_click)

    # Icono
    icono = cargar_icono(ruta_icono)
    if icono:
        lbl_icono = tk.Label(frame_boton, image=icono, bg=color_fondo)
        lbl_icono.pack(pady=5)
        lbl_icono.bind("<Button-1>", al_hacer_click)
        lbl_icono.bind("<Enter>", al_entrar)
        lbl_icono.bind("<Leave>", al_salir)
        frame_boton.icono = icono  # mantener referencia

    # Texto
    lbl_texto = tk.Label(
        frame_boton,
        text=texto,
        font=("Segoe UI Semibold", 12),
        fg="white",
        bg=color_fondo
    )
    lbl_texto.pack(pady=(0, 8))
    lbl_texto.bind("<Button-1>", al_hacer_click)
    lbl_texto.bind("<Enter>", al_entrar)
    lbl_texto.bind("<Leave>", al_salir)

# ====== BOTÓN DE CERRAR SESIÓN EN LA BARRA LATERAL ======
def cerrar_sesion():
    respuesta = messagebox.askyesno("Cerrar sesión", "¿Deseas cerrar sesión?")
    if respuesta:
        ventana.destroy()

btn_cerrar = tk.Button(
    barra,
    text=" ▶️Cerrar sesión",
    font=("Segoe UI Semibold", 12),
    bg="#C0392B",
    fg="white",
    activebackground="#922B21",
    cursor="hand2",
    command=cerrar_sesion
)
btn_cerrar.place(relx=0.93, rely=0.5, anchor="center")  # 0.85 → un poco hacia la izquierda


# ====== ZONA SCROLLABLE ======
zona_scroll = tk.Frame(ventana, bg="white")
zona_scroll.pack(fill="both", expand=True, pady=10)

canvas = tk.Canvas(zona_scroll, bg="#E9ECEF", highlightthickness=0)
canvas.pack(side="left", fill="both", expand=True)

scrollbar = ttk.Scrollbar(zona_scroll, orient="vertical", command=canvas.yview)
scrollbar.pack(side="right", fill="y")
canvas.configure(yscrollcommand=scrollbar.set)

# Frame interno con el contenido
contenido = tk.Frame(canvas, bg="#E9ECEF")
contenido_window = canvas.create_window((0, 0), window=contenido, anchor="n")

# Ajustar el área de scroll
def actualizar_scroll(event):
    canvas.configure(scrollregion=canvas.bbox("all"))
contenido.bind("<Configure>", actualizar_scroll)

# Centrar contenido automáticamente
def centrar_contenido(event):
    canvas.itemconfig(contenido_window, width=event.width)
canvas.bind("<Configure>", centrar_contenido)

# Control del scroll del mouse
def _on_mousewheel_windows(event):
    canvas.yview_scroll(-int(event.delta / 120), "units")

def _on_mousewheel_linux(event):
    if event.num == 4:  # scroll arriba
        canvas.yview_scroll(-1, "units")
    elif event.num == 5:  # scroll abajo
        canvas.yview_scroll(1, "units")

canvas.bind_all("<MouseWheel>", _on_mousewheel_windows)
canvas.bind_all("<Button-4>", _on_mousewheel_linux)
canvas.bind_all("<Button-5>", _on_mousewheel_linux)

# ====== CONTENIDO PRINCIPAL ======
titulo = tk.Label(
    contenido,
    text="BIENVENIDO, ADMINISTRADOR",
    font=("Arial Black", 26, "bold"),
    bg="#E9ECEF",
    fg="#000000"
)
titulo.pack(pady=30)

# ====== BOTONES GRANDES ======
def crear_boton_grande(texto, icono_path, comando=None):
    frame = tk.Frame(contenido, bg="white", bd=1, relief="solid", width=300, height=100)
    frame.pack(pady=20)
    frame.pack_propagate(False)

    def al_hacer_click(event):
        if comando:
            comando()

    frame.bind("<Button-1>", al_hacer_click)

    icono = cargar_icono(icono_path, (40, 40))
    if icono:
        icono_label = tk.Label(frame, image=icono, bg="white")
        icono_label.pack(side="left", padx=20)
        icono_label.bind("<Button-1>", al_hacer_click)
        frame.icono = icono

    texto_label = tk.Label(frame, text=texto, font=("Segoe UI", 13, "bold"), bg="white")
    texto_label.pack(side="left", padx=20)
    texto_label.bind("<Button-1>", al_hacer_click)

# Funciones de los botones grandes
def usuarios_registrados():
    messagebox.showinfo("Usuarios registrados", "ventana para los usuarios registrados")

def abrir_subir_documentos():
    messagebox.showinfo("Subir documentos", "Aquí se abrirá la ventana para subir documentos.")

def generar_informes():
    messagebox.showinfo("generar informes", "Aquí se podrán generar informes")

def verificar_usuarios():
    messagebox.showinfo("Verificación de usuarios", "Aquí se verifian los usuairos.")

# Crear botones principales
crear_boton_grande("Usuarios registrados", "icono_usuarios.png", usuarios_registrados)
crear_boton_grande("Subir documentos", "icono_subir_documentos.png", abrir_subir_documentos)
crear_boton_grande("Generar informes", "icono_generar_informes.png", generar_informes)
crear_boton_grande("Verificar usuarios", "icono_de_verificacion.png", verificar_usuarios)

# ====== MAINLOOP ======
ventana.mainloop()
