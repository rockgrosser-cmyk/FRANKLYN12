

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





# aqui va el contenido dentro del scroll 

# 🖼️ Canvas de fondo
canvas_mapa = tk.Canvas(contenido, width=1600, height=1200, highlightthickness=0)
canvas_mapa.pack(fill="both", expand=True)

# Imagen de fondo (puedes cambiar por tu "mapa.png")
try:
    bg = Image.open("fondo.png").resize((1600, 1200))
    bg_tk = ImageTk.PhotoImage(bg)
    canvas_mapa.create_image(0, 0, anchor="nw", image=bg_tk)
except:
    print("⚠️ No se encontró la imagen de fondo.")

# 🧭 Frame SUPERPUESTO sobre el canvas (tarjetas + título)
frame_superpuesto = tk.Frame(canvas_mapa, bg="#F5F5F5", highlightthickness=0, width=1700)
# 👇 AQUÍ defines el ancho directamente en el create_window
frame_window = canvas_mapa.create_window(
    800, 20,               # posición centrada
    window=frame_superpuesto,
    anchor="n",
    width=1300,            # 👈 ancho visible (ajústalo a tu gusto)
    height=1000            # 👈 alto del área
)

# Línea superior de color
barra = tk.Frame(frame_superpuesto, bg="#2F746E", height=200)
barra.pack(fill="x", pady=(0, 80))
barra.pack_propagate(False)

# Título principal
titulo = tk.Label(
    barra,
    text="Instituciones Aliadas",
    font=("Arial Black", 30, "bold"),
    fg="white",
    bg="#2F746E"
)
titulo.pack(anchor="center", pady=(50, 100))

# 📌 Contenedor de tarjetas
contenedor_docentes = tk.Frame(frame_superpuesto, bg="#F5F5F5")
contenedor_docentes.pack()

# 📋 Lista de instituciones con su link web
instituciones = [
    ("logo_alcaldia.png", "Alcaldía de Girardot", "https://www.girardot-cundinamarca.gov.co/"),
    ("logo_CAR.png", "CAR Río Bogotá", "https://www.car.gov.co/"),
    ("Piloto.png", "Universidad Piloto de Colombia", "https://www.unipiloto.edu.co/"),
    ("logo_de_gobernacion_de_cundinamarca.png", "Gobernación de Cundinamarca", "https://www.cundinamarca.gov.co/"),
    ("logo_secretaria_de_ambiente.png", "Secretaría de Ambiente", "https://www.ambientebogota.gov.co/"),
    ("logo_junta_de_Accion_comunal.png", "Junta de Acción Comunal", "https://www.mininterior.gov.co/"),
]

# 🧠 Guardar referencias de imágenes para evitar que se borren
imagenes_referencias = []

# 🔸 Parámetros de tarjetas
columnas_por_fila = 4
ancho_tarjeta = 280
alto_tarjeta = 220

# 🧩 Crear las tarjetas
for i, (img_path, nombre, url) in enumerate(instituciones):
    fila = i // columnas_por_fila
    col = i % columnas_por_fila

    tarjeta = tk.Frame(
        contenedor_docentes,
        bg="white",
        width=ancho_tarjeta,
        height=alto_tarjeta,
        highlightbackground="#2F746E",
        highlightthickness=1,
        bd=0
    )
    tarjeta.grid(row=fila, column=col, padx=20, pady=25)
    tarjeta.pack_propagate(False)

    # Cargar la imagen
    try:
        img = Image.open(img_path).resize((170, 130))
        img_tk = ImageTk.PhotoImage(img)
        imagenes_referencias.append(img_tk)
    except Exception as e:
        print(f"⚠️ Error cargando {img_path}: {e}")
        img_tk = tk.PhotoImage(width=170, height=130)
        imagenes_referencias.append(img_tk)

    # 🔗 Imagen como botón (clic abre el sitio)
    btn_logo = tk.Button(
        tarjeta,
        image=img_tk,
        bg="white",
        activebackground="white",
        bd=0,
        cursor="hand2",
        command=lambda enlace=url: webbrowser.open(enlace)
    )
    btn_logo.image = img_tk
    btn_logo.pack(pady=(15, 10))

    # 🔗 Nombre clicable (también abre el enlace)
    nombre_lbl = tk.Label(
        tarjeta,
        text=nombre,
        font=("Arial", 11, "bold"),
        fg="black",
        bg="white",
        justify="center",
    )
    nombre_lbl.pack(padx=10)
# Línea superior de color
barra = tk.Frame(frame_superpuesto, bg="#2F746E", height=30)
barra.pack(fill="x", pady=(150, 0))
barra.pack_propagate(False)




#hasta aqui
# AQUÍ VA LA INFORMACIÓN PARA EL SCROLL (tu contenido)
actualizar_scroll(None)  # Llamada manual para configurar todo

# Luego, reset al inicio (top) con delay para que se dibuje
canvas.after(200, lambda: canvas.yview_moveto(0))  # Delay mayor para asegurar dibujo completo



ventana.mainloop()