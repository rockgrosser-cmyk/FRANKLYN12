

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



#contenido para el scroll

# 🖼️ CANVAS DE FONDO
canvas_mapa = tk.Canvas(contenido, width=1600, height=2620, bg="white", highlightthickness=0)
canvas_mapa.pack(fill="both", expand=True)

# Imagen de fondo
try:
    bg = Image.open("fondo.png").resize((1600, 2700))
    bg_tk = ImageTk.PhotoImage(bg)
    canvas_mapa.create_image(0, 0, anchor="nw", image=bg_tk)
except:
    print("⚠️ No se encontró la imagen de fondo.")

# 🧭 FRAME SUPERPUESTO PRINCIPAL (contenido visual)
frame_superpuesto = tk.Frame(canvas_mapa, bg="#F5F7FA", highlightthickness=0, bd=0)

# 👇 AQUÍ defines el ancho directamente en el create_window
frame_window = canvas_mapa.create_window(
    800, 20,               # posición centrada
    window=frame_superpuesto,
    anchor="n",
    width=1300,            # 👈 ancho visible (ajústalo a tu gusto)
    height=2580            # 👈 alto del área
)


# ============================
# 🏙️ ENCABEZADO
# ============================
encabezado = tk.Frame(frame_superpuesto, bg="#0E2431", bd=0)
encabezado.pack(fill="x", pady=(0, 20))

titulo = tk.Label(
    encabezado,
    text="Conoce a Girardot",
    font=("Arial Black", 34),
    fg="white",
    bg="#0E2431"
)
titulo.pack(anchor="center", pady=(40, 10))

subtitulo = tk.Label(
    encabezado,
    text="Descubre la diversidad de nuestras comunas y corregimientos.\nElige una opción para explorar su historia, cultura y desarrollo.",
    font=("Arial", 14),
    fg="#C5D6E2",
    bg="#0E2431",
    justify="center"
)
subtitulo.pack(anchor="center", pady=(0, 30))

# ============================
# 📍 CONTENEDOR DE TARJETAS
# ============================
tarjetas_frame = tk.Frame(frame_superpuesto, bg="#F5F7FA")
tarjetas_frame.pack(anchor="center", pady=(20, 50))

# ============================
# 📚 DATOS DE COMUNAS Y CORREGIMIENTOS
# ============================

comunas = [
    {
        "nombre": "Comuna 1 - Centro",
        "desc": "Conformado por los barrios San Miguel, Centro, Granada, Sucre, Murillo Toro, "
                "Santander, Bogotá, Los Almendros, Blanco, La Magdalena, Bavaria, San Antonio y Miraflores.",
        "detalles": ["En el proyecto: Localidad", "En el proyecto: Infraestructura"],
        "imagen": "comuna1.png",
        "color": "#007ACC",
        "extra": "El Centro es el corazón histórico de Girardot, con arquitectura colonial y plazas emblemáticas que atraen turistas y actividades culturales."
    },
    {
        "nombre": "Comuna 2 - Sur",
        "desc": "Conformado por los barrios Puerto Montero, Puerto Cabrera, 10 De Mayo, 20 De Julio, "
                "Puerto Monguí, Urb. Tocarema, Santa Mónica, El Divino Niño, Bocas del Bogotá, Parques Bocas del Bogotá, "
                "Acacias, Alto de La Cruz, Alto del Rosario, Las Rosas, El Porvenir y Portal De Santa Mónica.",
        "detalles": ["En el proyecto: Cahaicus", "En el proyecto: Participación ciudadana"],
        "imagen": "comuna2.png",
        "color": "#2E8B57",
        "extra": "El Sur combina zonas residenciales y parques comunitarios, fomentando actividades de participación ciudadana y eventos locales."
    },
    {
        "nombre": "Comuna 3 - Occidente",
        "desc": "Conformado por los barrios Arrayanes, Esperanza, Quinto Patio, Buenos Aires, Parques de Andalucía, "
                "La Colina Campestre, San Luis, Santa Helena, La Colina, Villa Alexander, La Arboleda, Centenario, "
                "Cámbulos, Las Mercedes, Gólgota, Meneses, Estación, Gaitán, El Paraíso, Villampiss, El Portal de Los Almendros, "
                "Villa Cecilia, Vivisolo I y II (Santa Paula 1), Santa Isabel, La Maravilla, Santa Paula Resort (2), "
                "Los Mangos, El Nogal, Guadalquivir, Madeiral El Portal de Los Cauchos y Asocomún.",
        "detalles": ["En el proyecto: Parques", "En el proyecto: Comunidad"],
        "imagen": "comuna3.png",
        "color": "#E67E22",
        "extra": "Occidente es reconocido por sus áreas verdes y senderos ecológicos, ideal para actividades recreativas y eventos culturales al aire libre."
    },
    {
        "nombre": "Comuna 4 - Norte",
        "desc": "Conformado por los barrios Tejares Del Norte, Rosa Blanca, Los Rosales, Santa Rita, "
                "Alicante, Los Naranjos, Altos del Peñón, Parque Central, Condominio Montana, Esperanza Norte, "
                "Madrigal, El Edén, Altos del Chicala, Mi Futuro, Esmeralda III, Bosques del Norte, San Fernando, "
                "Juan Pablo II, Diamante, Diamante Popular, Esmeralda, Ciudad Montes, Brisas de Girardot, Zarzuela, "
                "La Tatiana, La Cuarenta, El Refugio, Balcones II, Palmeras del Norte, Alcatraz, "
                "Portachuelo I y II, Volver A Vivir I y II, Bello Horizonte y Solaris.",
        "detalles": ["En el proyecto: Kendy", "En el proyecto: Espacios verdes"],
        "imagen": "comuna4.png",
        "color": "#16A085",
        "extra": "El Norte se destaca por sus proyectos de urbanismo sostenible y espacios públicos que promueven la educación ambiental y social."
    },
    {
        "nombre": "Comuna 5 - Oriente",
        "desc": "Conformado por los barrios Salsipuedes, Santa Fe, Brisas del Bogotá, Obrero, "
                "Los Buganbiles, San Jorge, La Magdalena, Villa Paola (La Trinitaria), Villa Yaneth, "
                "Magdalena III, La Campiña, La Victoria, Santa María del Peñón, Los Guaduales, El Triunfo, "
                "Kennedy, Lagos del Peñón, Villa Kennedy, La Carolina, Santa Lucia, Girasol, Portachuelo, "
                "El Cedrito, El Cedro, Villa Olarte y El Peñón.",
        "detalles": ["En el proyecto: Urbanismo", "En el proyecto: Educación"],
        "imagen": "comuna5.png",
        "color": "#8E44AD",
        "extra": "El Oriente combina tradición y modernidad, con iniciativas de educación comunitaria y desarrollo urbano integrado."
    },
]

corregimientos = [
    {
        "nombre": "Corregimiento 1 - Guabinal",
        "desc": "Zona rural con tradición agrícola y paisajes naturales excepcionales.",
        "detalles": "Actividades: Agricultura, ganadería, turismo rural.",
        "imagen": "corregimiento1.png",
        "color": "#16A085",
        "extra": "Guabinal se caracteriza por sus fincas productivas y rutas de ecoturismo, ofreciendo experiencias de turismo sostenible y educación ambiental."
    },
    {
        "nombre": "Corregimiento 2 - Barzalosa",
        "desc": "Reconocido por sus fincas, balnearios y gastronomía típica.",
        "detalles": "Actividades: Turismo, recreación y producción artesanal.",
        "imagen": "coreegimiento2.png",
        "color": "#8E44AD",
        "extra": "Barzalosa organiza festivales culturales y tiene senderos ecológicos únicos, promoviendo la cultura local y el turismo rural."
    },
]


# ============================
# 🧩 FUNCIÓN PARA ACTUALIZAR TARJETAS
# ============================
def crear_tarjeta(item):
    color_principal = item["color"]

    tarjeta = tk.Frame(tarjetas_frame, bg="white", highlightbackground="#D9E1E8", highlightthickness=1, bd=0)
    tarjeta.pack(fill="x", padx=80, pady=20, ipadx=10, ipady=10)

    # Línea superior de color
    linea_color = tk.Frame(tarjeta, bg=color_principal, height=6)
    linea_color.pack(fill="x", side="top")

    contenido_tarjeta = tk.Frame(tarjeta, bg="white")
    contenido_tarjeta.pack(fill="x", padx=20, pady=15)

    # Imagen siempre visible
    try:
        img = Image.open(item["imagen"]).resize((250, 160))
        img_tk = ImageTk.PhotoImage(img)
    except:
        img_tk = tk.PhotoImage(width=250, height=160)

    lbl_img = tk.Label(contenido_tarjeta, image=img_tk, bg="white")
    lbl_img.image = img_tk
    lbl_img.pack(side="left", padx=(0, 30))

    # Frame de texto a la derecha
    texto_frame = tk.Frame(contenido_tarjeta, bg="white")
    texto_frame.pack(side="left", fill="both", expand=True)

    # Nombre
    lbl_nombre = tk.Label(texto_frame, text=item["nombre"], font=("Arial Black", 16),
                          bg="white", fg=color_principal, anchor="w")
    lbl_nombre.pack(anchor="w", pady=(0, 10))

    # Información principal siempre visible
    lbl_desc = tk.Label(texto_frame, text=item["desc"], font=("Arial", 12),
                        bg="white", fg="#333333", wraplength=800, justify="left")
    lbl_desc.pack(anchor="w", pady=(0, 10))

    lbl_detalles = tk.Label(texto_frame, text="\n".join(item["detalles"]) if isinstance(item["detalles"], list) else item["detalles"],
                            font=("Arial", 11), bg="white", fg="#555555", wraplength=800, justify="left")
    lbl_detalles.pack(anchor="w", pady=(0, 10))

    # Frame para información adicional específica de cada ítem
    adicionales_frame = tk.Frame(texto_frame, bg="white")
    adicionales_frame.pack_forget()  # empieza oculto

    # Función toggle para mostrar/ocultar info adicional
    def toggle_adicionales():
        if adicionales_frame.winfo_ismapped():
            adicionales_frame.pack_forget()
            btn_mas.config(text="Ver más ➜")
        else:
            # Aquí puedes poner info extra específica de cada item
            if not adicionales_frame.winfo_children():
                if "extra" in item:
                    lbl_extra = tk.Label(adicionales_frame, text=item["extra"],
                                         font=("Arial", 11), bg="white", fg="#555555",
                                         wraplength=800, justify="left")
                    lbl_extra.pack(anchor="w", pady=(0, 10))
            adicionales_frame.pack(anchor="w", pady=(0, 10), fill="x")
            btn_mas.config(text="Ver menos ⬅️")
        frame_superpuesto.update_idletasks()
        canvas_mapa.itemconfigure(frame_window, height=frame_superpuesto.winfo_height())

    # Botón Ver más
    btn_mas = tk.Button(texto_frame, text="Ver más ➜", font=("Arial", 11, "bold"),
                        bg=color_principal, fg="white", activebackground=color_principal,
                        activeforeground="white", relief="flat", padx=10, pady=5,
                        command=toggle_adicionales)
    btn_mas.pack(anchor="w", pady=(5, 0))



# -------------------
# Función actualizar tarjetas (comunas + corregimientos)
# -------------------
def actualizar_tarjetas():
    for widget in tarjetas_frame.winfo_children():
        widget.destroy()

    # Comunas
    for item in comunas:
        crear_tarjeta(item)

    # Título corregimientos
    lbl_correg = tk.Label(tarjetas_frame, text="🌄 Corregimientos", font=("Arial Black", 20),
                          bg="#F5F7FA", fg="#1B998B")
    lbl_correg.pack(anchor="w", padx=80, pady=(40, 20))

    # Corregimientos
    for item in corregimientos:
        crear_tarjeta(item)

    # Ajustar altura frame
    frame_superpuesto.update_idletasks()
    canvas_mapa.itemconfigure(frame_window, height=frame_superpuesto.winfo_height())


# -------------------
# Inicializar
# -------------------
actualizar_tarjetas()
actualizar_scroll(None)
canvas.after(200, lambda: canvas.yview_moveto(0))






#hasta aqui

actualizar_scroll(None)  # Llamada manual para configurar todo

# Luego, reset al inicio (top) con delay para que se dibuje
canvas.after(200, lambda: canvas.yview_moveto(0))  # Delay mayor para asegurar dibujo completo
ventana.mainloop()