

import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import webbrowser

# Ventana principal
ventana = tk.Tk()
ventana.title("Base de datos PS Sostenibilidad Territorial Girardot 2025")
ventana.state('zoomed')
ventana.configure(bg="black")

# Lineas de color
# Línea blanca 
barra = tk.Frame(ventana, bg="white", height=120)
barra.pack(fill="x", pady=0)
barra.pack_propagate(False) 

# Logo de la piloto
Logo= tk.Frame(barra, bg="white")
Logo.pack(side=tk.LEFT, padx=(30, 0)) 

try:
    imagen_pil_izq = Image.open("Piloto.png").resize((250, 110))
    imagen_tk_izq = ImageTk.PhotoImage(imagen_pil_izq)
    btn_logo_izq = tk.Button(Logo,image=imagen_tk_izq,bd=0,bg="white",activebackground="white",cursor="hand2")
    btn_logo_izq.image = imagen_tk_izq  # mantener referencia
    btn_logo_izq.pack(side=tk.LEFT, padx=10)
except Exception as e:
    print(f"⚠️ Error al cargar la imagen izquierda: {e}")

#titulo del proyecto
titulo = tk.Label(barra,text="BASE DE DATOS PS SOSTENIBILIDAD\nTERRITORIAL GIRARDOT 2025",font=("Arial Black", 24, "bold"),fg="#000000",bg="white")
titulo.pack(side=tk.LEFT, expand=True)

# Línea roja
barra_menu = tk.Frame(ventana, bg="#FF2E2E", height=50)
barra_menu.pack(fill="x")

# Línea negra
linea_negra = tk.Frame(ventana, bg="black", height=20)
linea_negra.pack(fill="x")

# Imagen del login
frame_redes = tk.Frame(barra, bg="white")
frame_redes.pack(side=tk.RIGHT, padx=(0, 80))
redes_sociales = [
    ("Login.png", "https://twitter.com", 3, 6 ),]
for archivo_imagen, url, fila, columna in redes_sociales:
    try:
        imagen_pil = Image.open(archivo_imagen).resize((90, 70))
        imagen_tk = ImageTk.PhotoImage(imagen_pil)
        btn = tk.Button(frame_redes,
        image=imagen_tk,
        command=lambda u=url: webbrowser.open(u),
        bd=0,            # 👈 sin borde
        relief="flat",   # 👈 sin relieve
        bg="white",      # 👈 igual al fondo
        activebackground="white" ) # 👈 evita que cambie al hacer clic)
        btn.image = imagen_tk
        btn.grid(row=fila, column=columna, padx=10)
    except:
        continue

    btn.image = imagen_tk 
    btn.pack(side=tk.LEFT, padx=10)

# opción del menú
opciones = ["Inicio", "Conoce el proyecto", "Quienes somos", "Comunas", "Instituciones aliadas"]
botones = []
boton_activo = None

def activar_boton(boton):
    global boton_activo
    for b in botones:
        b.config(bg="#FF2E2E", fg="white", relief="flat")
    boton.config(bg="white", fg="#FF2E2E", relief="raised")
    boton_activo = boton

contenedor_botones = tk.Frame(barra_menu, bg="#FF2E2E")
contenedor_botones.pack(expand=True)

for opcion in opciones:
    b = tk.Button(contenedor_botones,text=opcion,font=("Arial", 13, "bold"),fg="white",bg="#FF2E2E",activebackground="white",activeforeground="#FF2E2E",relief="flat",padx=15,pady=10,command=lambda btn=opcion: print(f"Seleccionado: {btn}"))
    b.pack(side="left", padx=80)
    botones.append(b)

for b in botones:
    b.config(command=lambda boton=b: activar_boton(boton))



# scrollable 
zona_scroll = tk.Frame(ventana)
zona_scroll.pack(fill="both", expand=True, pady=10)

canvas = tk.Canvas(zona_scroll, bg="white", highlightthickness=0)
canvas.pack(side="left", fill="both", expand=True)

scrollbar = ttk.Scrollbar(zona_scroll, orient="vertical", command=canvas.yview)
scrollbar.pack(side="right", fill="y")
canvas.configure(yscrollcommand=scrollbar.set)

# Frame interno con contenido scrollable
contenido = tk.Frame(canvas, bg="white")

# Guardamos referencia al objeto de ventana y usamos anchor="w" para centrar horizontal
canvas_window = canvas.create_window((0, 0), window=contenido, anchor="w")  # 'w' alinea a izquierda de la posición x

def actualizar_scroll(event):
    # Configura la región de scroll
    canvas.configure(scrollregion=canvas.bbox("all"))
    
    # Recentra horizontalmente el contenido para que no se corra al redimensionar
    if contenido.winfo_ismapped():  # Solo si el frame está visible
        canvas_width = canvas.winfo_width()
        contenido_width = contenido.winfo_reqwidth()  # Ancho requerido (natural) del contenido
        if canvas_width > 1 and contenido_width > 1:  # Evita errores en init
            x_pos = (canvas_width / 2) - (contenido_width / 2)
            canvas.coords(canvas_window, x_pos, 0)  # Actualiza posición x (y=0 fijo para arriba)

# Binds (sin cambios)
contenido.bind("<Configure>", actualizar_scroll)
canvas.bind("<Configure>", lambda e: actualizar_scroll(e))

# mouse (sin cambios)
def _on_mousewheel_windows(event):
    canvas.yview_scroll(-int(event.delta/120), "units")

def _on_mousewheel_linux(event):
    if event.num == 4:  # scroll arriba
        canvas.yview_scroll(-1, "units")
    elif event.num == 5:  # scroll abajo
        canvas.yview_scroll(1, "units")

# Para Windows y Mac
canvas.bind_all("<MouseWheel>", _on_mousewheel_windows)
# Para Linux
canvas.bind_all("<Button-4>", _on_mousewheel_linux)
canvas.bind_all("<Button-5>", _on_mousewheel_linux)


# aquí va la información para el scroll 


# =====================================================
# 👥 EQUIPO DOCENTES Y ESTUDIANTES (dentro del scroll)
# =====================================================

# 🖼️ Fondo principal oscuro dentro del frame scrollable
canvas_mapa = tk.Canvas(contenido, width=1600, height=1800, bg="#0B1E2D", highlightthickness=0)
canvas_mapa.pack(fill="both", expand=True)

# Frame principal sobre el fondo
frame_superpuesto = tk.Frame(canvas_mapa, bg="#0B1E2D", highlightthickness=0)
canvas_mapa.create_window(800, 80, window=frame_superpuesto, anchor="n")

# =====================================================
# 🧑‍🏫 DOCENTES
# =====================================================
frame_docentes = tk.Frame(frame_superpuesto, bg="#0B1E2D")
frame_docentes.pack(pady=60)

titulo_docentes = tk.Label(
    frame_docentes,
    text="Conoce a Nuestro Equipo Docente",
    font=("Segoe UI Semibold", 28),
    fg="white",
    bg="#0B1E2D"
)
titulo_docentes.pack(anchor="center", pady=(10, 5))

subtitulo_docentes = tk.Label(
    frame_docentes,
    text="Impulsados por la pasión y la experiencia, construimos el futuro.",
    font=("Segoe UI", 14),
    fg="#B0C4D4",
    bg="#0B1E2D"
)
subtitulo_docentes.pack(anchor="center", pady=(0, 30))

contenedor_docentes = tk.Frame(frame_docentes, bg="#0B1E2D")
contenedor_docentes.pack()

docentes = [
    ("hombre.png", "Ing. Benito", "Docente experto en frontend con 4 años de experiencia."),
    ("Mujer.png", "Ing. Sofía", "Investigadora y docente con 5 años de experiencia."),
    ("hombre.png", "Ing. Carlos", "Desarrollador backend y mentor académico."),
    ("Mujer.png", "Ing. Luisa", "Docente experta en inteligencia artificial."),
]

columnas_por_fila = 4

for i, (img_path, nombre, desc) in enumerate(docentes):
    fila = i // columnas_por_fila
    col = i % columnas_por_fila

    tarjeta = tk.Frame(
        contenedor_docentes,
        bg="#132C3E",
        relief="flat",
        highlightbackground="#1F3E53",
        highlightthickness=1,
        width=250,
        height=320
    )
    tarjeta.grid(row=fila, column=col, padx=25, pady=25)
    tarjeta.pack_propagate(False)

    try:
        img = Image.open(img_path).resize((120, 120))
        img_tk = ImageTk.PhotoImage(img)
        tarjeta.img_ref = img_tk
    except:
        img_tk = tk.PhotoImage(width=120, height=120)
        tarjeta.img_ref = img_tk

    lbl_img = tk.Label(tarjeta, image=img_tk, bg="#132C3E")
    lbl_img.pack(pady=(20, 10))

    lbl_nombre = tk.Label(
        tarjeta,
        text=nombre,
        font=("Segoe UI Semibold", 13),
        fg="white",
        bg="#132C3E"
    )
    lbl_nombre.pack()

    lbl_desc = tk.Label(
        tarjeta,
        text=desc,
        wraplength=200,
        justify="center",
        font=("Segoe UI", 10),
        fg="#B8D1E0",
        bg="#132C3E"
    )
    lbl_desc.pack(pady=(10, 0))

# =====================================================
# 🎓 ESTUDIANTES
# =====================================================
frame_estudiantes = tk.Frame(frame_superpuesto, bg="#0B1E2D")
frame_estudiantes.pack(pady=60)

titulo_estudiantes = tk.Label(
    frame_estudiantes,
    text="Estudiantes Colaboradores",
    font=("Segoe UI Semibold", 28),
    fg="white",
    bg="#0B1E2D"
)
titulo_estudiantes.pack(anchor="center", pady=(10, 5))

subtitulo_estudiantes = tk.Label(
    frame_estudiantes,
    text="Jóvenes talentos que contribuyen con innovación y creatividad.",
    font=("Segoe UI", 14),
    fg="#B0C4D4",
    bg="#0B1E2D"
)
subtitulo_estudiantes.pack(anchor="center", pady=(0, 30))

contenedor_estudiantes = tk.Frame(frame_estudiantes, bg="#0B1E2D")
contenedor_estudiantes.pack()

estudiantes = [
    ("Mujer.png", "Laura Gómez", "Practicante de diseño UX/UI."),
    ("hombre.png", "Andrés Pérez", "Desarrollador junior backend."),
    ("Mujer.png", "Camila Torres", "Asistente de investigación."),
    ("hombre.png", "David Ruiz", "Estudiante de Data Science."),
]

for i, (img_path, nombre, desc) in enumerate(estudiantes):
    fila = i // columnas_por_fila
    col = i % columnas_por_fila

    tarjeta = tk.Frame(
        contenedor_estudiantes,
        bg="#132C3E",
        relief="flat",
        highlightbackground="#1F3E53",
        highlightthickness=1,
        width=250,
        height=320
    )
    tarjeta.grid(row=fila, column=col, padx=25, pady=25)
    tarjeta.pack_propagate(False)

    try:
        img = Image.open(img_path).resize((120, 120))
        img_tk = ImageTk.PhotoImage(img)
        tarjeta.img_ref = img_tk
    except:
        img_tk = tk.PhotoImage(width=120, height=120)
        tarjeta.img_ref = img_tk

    lbl_img = tk.Label(tarjeta, image=img_tk, bg="#132C3E")
    lbl_img.pack(pady=(20, 10))

    lbl_nombre = tk.Label(
        tarjeta,
        text=nombre,
        font=("Segoe UI Semibold", 13),
        fg="white",
        bg="#132C3E"
    )
    lbl_nombre.pack()

    lbl_desc = tk.Label(
        tarjeta,
        text=desc,
        wraplength=200,
        justify="center",
        font=("Segoe UI", 10),
        fg="#B8D1E0",
        bg="#132C3E"
    )
    lbl_desc.pack(pady=(10, 0))

# 🧩 Importante: actualiza scroll una vez cargado el contenido
actualizar_scroll(None)
canvas.after(200, lambda: canvas.yview_moveto(0))





# AQUÍ VA LA INFORMACIÓN PARA EL SCROLL (tu contenido)
actualizar_scroll(None)  # Llamada manual para configurar todo

# Luego, reset al inicio (top) con delay para que se dibuje
canvas.after(200, lambda: canvas.yview_moveto(0))  # Delay mayor para asegurar dibujo completo

ventana.mainloop()