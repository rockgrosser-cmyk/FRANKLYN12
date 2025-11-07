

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
canvas.create_window((0, 0), window=contenido, anchor="nw")

def actualizar_scroll(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

contenido.bind("<Configure>", actualizar_scroll)

# mouse 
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
canvas_mapa = tk.Canvas(contenido, width=1600, height=1400, bg="white", highlightthickness=0)
canvas_mapa.pack(fill="both", expand=True)

# Imagen de fondo (suave, opcional)
try:
    bg = Image.open("fondo.png").resize((1600, 1500))
    bg_tk = ImageTk.PhotoImage(bg)
    canvas_mapa.create_image(0, 0, anchor="nw", image=bg_tk)
except:
    print("⚠️ No se encontró la imagen de fondo.")

# 🧭 Frame SUPERPUESTO
frame_superpuesto = tk.Frame(canvas_mapa, bg="white", highlightthickness=0)
canvas_mapa.create_window(800, 80, window=frame_superpuesto, anchor="n")  # centrado

# Línea decorativa superior
barra = tk.Frame(frame_superpuesto, bg="#2F746E", height=200)
barra.pack(fill="x",pady=(0, 50))
barra.pack_propagate(False)

# 📌 Título
titulo = tk.Label(
    barra,
    text="Conoce acerca de nuestro proyecto",
    font=("Arial Black", 26, "bold"),
    fg="white",
    bg="#2F746E",
    justify="center"
)
titulo.pack(anchor="center", pady=(60, 40))

# 🖼️ Imagen central
try:
    img = Image.open("Bosque.png").resize((900, 400))
    img_tk = ImageTk.PhotoImage(img)
    lbl_img = tk.Label(frame_superpuesto, image=img_tk, bg="white")
    lbl_img.image = img_tk
    lbl_img.pack(pady=(0, 15))
except:
    print("⚠️ No se encontró la imagen central.")

# 📝 Texto descriptivo
descripcion = tk.Label(
    frame_superpuesto,
    text="Plataforma para la gestión y consulta de información geoespacial para el desarrollo sostenible de Girardot.El Proyecto " \
    "Sembrando Futuro busca fortalecer las capacidades tecnológicas de jóvenes en comunidades rurales, brindando formación gratuita" \
    " en programación y herramientas digitales. A través de alianzas estratégicas, buscamos reducir brechas digitales y generar nuevas " \
    "oportunidades de empleo.",
    font=("Arial", 13),
    bg="white",
    fg="#333333",
    wraplength=800,
    justify="center"
)
descripcion.pack(anchor="center", pady=(30, 60))

# 📌 Contenedor de dos columnas
info_container = tk.Frame(frame_superpuesto, bg="white")
info_container.pack(pady=10, padx=40, fill="x")

# ==================================================
# 📍 Columna Izquierda - Objetivos Específicos
# ==================================================
col_izq = tk.Frame(info_container, bg="white")
col_izq.pack(side="left", expand=True, fill="both", padx=40)

titulo_objetivos = tk.Label(
    col_izq,
    text="📌 Objetivos Específicos",
    font=("Arial Black", 16),
    fg="#003366",
    bg="white",
    anchor="w"
)
titulo_objetivos.pack(anchor="w", pady=(0,10))

objetivos = [
    "Recopilar datos ambientales, sociales y económicos.",
    "Facilitar el análisis de indicadores de sostenibilidad.",
    "Apoyar la toma de decisiones estratégicas.",
    "Promover participación ciudadana informada.",
    "Generar reportes y visualizaciones interactivas."
]

for obj in objetivos:
    lbl = tk.Label(
        col_izq,
        text="• " + obj,
        font=("Arial", 12),
        bg="white",
        fg="#333333",
        justify="left",
        wraplength=500
    )
    lbl.pack(anchor="w", pady=2)

# ==================================================
# 📍 Columna Derecha - Público Objetivo + Etapa Actual
# ==================================================
col_der = tk.Frame(info_container, bg="white")
col_der.pack(side="left", expand=True, fill="both", padx=40)

titulo_publico = tk.Label(
    col_der,
    text="👥 Público Objetivo",
    font=("Arial Black", 16),
    fg="#003366",
    bg="white",
    anchor="w"
)
titulo_publico.pack(anchor="w", pady=(0,10))

texto_publico = (
    "Entidades gubernamentales locales, investigadores, estudiantes, "
    "organizaciones no gubernamentales y ciudadanos interesados en el futuro "
    "de Girardot."
)

lbl_publico = tk.Label(
    col_der,
    text=texto_publico,
    font=("Arial", 12),
    bg="white",
    fg="#333333",
    wraplength=500,
    justify="left"
)
lbl_publico.pack(anchor="w", pady=(0,20))

titulo_etapa = tk.Label(
    col_der,
    text="📅 Etapa Actual",
    font=("Arial Black", 16),
    fg="#003366",
    bg="white",
    anchor="w"
)
titulo_etapa.pack(anchor="w", pady=(0,10))

lbl_etapa = tk.Label(
    col_der,
    text="Fase de Desarrollo y Recopilación Inicial (2024–2025).",
    font=("Arial", 12),
    bg="white",
    fg="#333333",
    wraplength=500,
    justify="left"
)
lbl_etapa.pack(anchor="w")

# 📝 Texto descriptivo
descripcion = tk.Label(
    frame_superpuesto,
    text="Para conocer mas acerca de nuestro proyecto, por favor visitar " \
    "nuestras redes sociales, las cuales se encuentran abajo de esta descripción.",
    font=("Arial", 13),
    bg="white",
    fg="#333333",
    wraplength=800,
    justify="center"
)
descripcion.pack(anchor="center", pady=(30, 60))


# Frame para las imágenes y botones (centrado)
frame_redes = tk.Frame(frame_superpuesto, bg="white")
frame_redes.pack(side=tk.BOTTOM, pady=20)

#imagenes de los logos y las url
redes_sociales = [
    ("tu-face.png","https://facebook.com", 0, 0 ),
    ("tu-ig.png","https://instagram.com", 0, 1 ),
    ("tu-wsap.png", "https://web.whatsapp.com", 0, 2 ),
    ("tutir.png", "https://twitter.com", 0, 3 ),
]
for archivo_imagen, url, fila, columna in redes_sociales:
    try:
        imagen_pil = Image.open(archivo_imagen).resize((50, 30))
        imagen_tk = ImageTk.PhotoImage(imagen_pil)
        btn = tk.Button(frame_redes, image=imagen_tk, bd=0, command=lambda u=url: webbrowser.open(u))
        btn.image = imagen_tk
        btn.grid(row=fila, column=columna, padx=40)
    except:
        continue

#hasta aqui



ventana.mainloop()