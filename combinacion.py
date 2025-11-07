

import tkinter as tk
from tkinter import ttk, Toplevel,messagebox
from PIL import Image, ImageTk,ImageEnhance, ImageFilter, ImageOps, ImageDraw
import webbrowser

# Ventana principal
ventana = tk.Tk()
ventana.title("Base de datos PS Sostenibilidad Territorial Girardot 2025")
ventana.state('zoomed')
ventana.configure(bg="black")

global contenido
frame_contenido = None



#frame principal 
frame_principal = tk.Frame(ventana, bg="#E0E1E2")
frame_principal.pack(fill="both", expand=True)
#hasta aqui va




# Desde aqui van la ianformacion para los indicadores de las comunas 
datos_comunas = {
    1: {"nombre": "Comuna 1 - Centro", "poblacion": "12,400", "ipm": "38%", "zonas_verdes": "25 ha", "fotos": ["comuna1.png", "comuna1.1.png"],
        "maps": "https://www.google.com/maps/place/Girardot,+Centro/"},
    2: {"nombre": "Comuna 2 - Sur", "poblacion": "10,800", "ipm": "41%", "zonas_verdes": "18 ha", "fotos": ["Comuna2.png", "comunas2.2.png"],
        "maps": "https://www.google.com/maps/place/Girardot,+Sur/"},
    3: {"nombre": "Comuna 3 - Occidente", "poblacion": "15,200", "ipm": "30%", "zonas_verdes": "12 ha", "fotos": ["comuna3.png", "comuna3.3.png"],
        "maps": "https://www.google.com/maps/place/Girardot,+Occidente/"},
    4: {"nombre": "Comuna 4 - Norte", "poblacion": "9,500", "ipm": "43%", "zonas_verdes": "21 ha", "fotos": ["comuna4.png", "comuna4.4.png"],
        "maps": "https://www.google.com/maps/place/Girardot,+Norte/"},
    5: {"nombre": "Comuna 5 - Oriente", "poblacion": "8,700", "ipm": "36%", "zonas_verdes": "16 ha", "fotos": ["comuna5.png", "comuna5.5.png"],
        "maps": "https://www.google.com/maps/place/Girardot,+Oriente/"},
}
# hasta aqui 



#aqui va la funcion del login para que funcione ese login correctamente 

#hasta aqui 





# -------------------------------
# ENCABEZADO, titulo, logo de la piloto, boton del login, linea blanca, linea roja, linea negra, botones de la linea roja
# -------------------------------
barra = tk.Frame(frame_principal, bg="white", height=120)
barra.pack(fill="x", side="top")
barra.pack_propagate(False)

# Logo izquierdo
Logo = tk.Frame(barra, bg="white")
Logo.pack(side=tk.LEFT, padx=(30, 0))
try:
    imagen_pil_izq = Image.open("Piloto.png").resize((250, 110))
    imagen_tk_izq = ImageTk.PhotoImage(imagen_pil_izq)
    btn_logo_izq = tk.Button(Logo, image=imagen_tk_izq, bd=0, bg="white", cursor="hand2")
    btn_logo_izq.image = imagen_tk_izq
    btn_logo_izq.pack(side=tk.LEFT, padx=10)
except:
    pass

# Titulo
titulo = tk.Label(barra, text="BASE DE DATOS PS SOSTENIBILIDAD\nTERRITORIAL GIRARDOT 2025",font=("Arial Black", 24, "bold"), fg="#000", bg="white")
titulo.pack(side=tk.LEFT, expand=True)

# Líneas roja y negra
linea_roja = tk.Frame(frame_principal, bg="#E53935", height=50)
linea_roja.pack(fill="x", side="top")

linea_negra = tk.Frame(frame_principal, bg="#1B1B1B", height=20)
linea_negra.pack(fill="x", side="top")


#aqui va la creacion del LOGIN
# Imagen del login
frame_redes = tk.Frame(barra, bg="white")
frame_redes.pack(side=tk.RIGHT, padx=(0, 80))
redes_sociales = [
    ("Login.png", 3, 6 ),]

for archivo_imagen, fila, columna in redes_sociales:
    try:
        imagen_pil = Image.open(archivo_imagen).resize((90, 70))
        imagen_tk = ImageTk.PhotoImage(imagen_pil)
        
        # Botón con imagen que llama a validar_login()
        btn = tk.Button(
            frame_redes,
            image=imagen_tk,
            bd=0,            # sin borde
            relief="flat",   # sin relieve
            bg="white",      # igual al fondo
            activebackground="white",  # evita que cambie al hacer clic
            cursor="hand2"
        )
        btn.image = imagen_tk  # mantener referencia
        btn.grid(row=fila, column=columna, padx=10, pady=10)
        
    except Exception as e:
        print(f"Error cargando imagen {archivo_imagen}: {e}")
        continue


    btn.image = imagen_tk 
    btn.pack(side=tk.LEFT, padx=10)
#hasta aqui va la creacion del login


# botones que van dentro de la linea roja
# --- Menú de opciones ---
opciones = ["Inicio", "Conoce el proyecto", "Quienes somos", "Comunas", "Instituciones aliadas"]
botones = []
boton_activo = None
#hasta aqui 
#hasta aqui va el encabezado


#desde aqui va la zona con scroll de la pagina 
# scrollable
zona_scroll = tk.Frame(frame_principal)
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
#hasta aqui va la zona de scroll










# AQUI VA TODA LA INFORMACION QUE VAYA A ESTAR DENTRO DEL SCROLL


#limpiar los contenidos de los def. inicio, proyecto, quienes somos, comunas y instituiones aliadas 
def limpiar_contenido():
    global contenido
    try:
        if contenido and contenido.winfo_exists():
            for widget in contenido.winfo_children():
                widget.destroy()
    except Exception:
        # Si el frame ya no existe (por ejemplo, al volver del login)
        pass
# hasta aqui va la limpieza 


# mostrar el inicio la función del boton de INICIO
def mostrar_inicio():
    limpiar_contenido()
    def crear_contenido_principal():
        global canvas_mapa, panel_comunas, imagen_mapa_tk, imagen_comunas_tk

        # --- Canvas principal del scroll ---
        canvas_mapa = tk.Canvas(contenido, width=1600, height=1280, bg="white", highlightthickness=0)
        canvas_mapa.pack(pady=0)

        # --- Imagen de fondo ---
        try:
            imagen_mapa = Image.open("fondo.png").resize((1600, 1180))
            imagen_mapa_tk = ImageTk.PhotoImage(imagen_mapa)
            canvas_mapa.create_image(0, 0, anchor="nw", image=imagen_mapa_tk)
        except FileNotFoundError:
            print("⚠️ No se encontró la imagen 'fondo.png'")

        # --- Imagen del mapa de comunas con mejora visual ---
        try:
            imagen_comunas = Image.open("comunas2.png").resize((960, 540)).convert("RGBA")

            imagen_color = ImageEnhance.Color(imagen_comunas).enhance(1.3)
            imagen_contraste = ImageEnhance.Contrast(imagen_color).enhance(1.15)

            sombra = Image.new("RGBA", (980, 560), (0, 0, 0, 0))
            sombra_dibujo = ImageDraw.Draw(sombra)
            sombra_dibujo.rectangle((10, 10, 960, 540), fill=(180, 200, 255, 70))
            sombra = sombra.filter(ImageFilter.GaussianBlur(8))

            mapa_final = Image.new("RGBA", sombra.size, (255, 255, 255, 0))
            mapa_final.paste(sombra, (0, 0), sombra)
            mapa_final.paste(imagen_contraste, (10, 10), imagen_contraste)

            mask = Image.new("L", mapa_final.size, 0)
            draw_mask = ImageDraw.Draw(mask)
            draw_mask.rounded_rectangle((0, 0, mapa_final.width, mapa_final.height), 25, fill=255)
            mapa_final.putalpha(mask)

            imagen_comunas_tk = ImageTk.PhotoImage(mapa_final)
            x = (1100 - mapa_final.width) // 2
            y = 10
            canvas_mapa.create_image(x, y, anchor="nw", image=imagen_comunas_tk)

        except FileNotFoundError:
            print("⚠️ No se encontró la imagen 'Comunas.png'")

        # Guardar referencias
        canvas_mapa.imagen_mapa_tk = imagen_mapa_tk
        canvas_mapa.imagen_comunas_tk = imagen_comunas_tk

        # ======= 📍 Botones numerados sobre las comunas =======
        def estilo_boton_comuna():
            return {
                "font": ("Segoe UI Semibold", 13),
                "bg": "#229A9A",
                "fg": "white",
                "activebackground": "#176D6D",
                "activeforeground": "white",
                "relief": "flat",
                "width": 3,
                "height": 1,
                "bd": 0,
                "cursor": "hand2",
            }
        posiciones_comunas = [
            (220, 490),
            (460, 500),
            (350, 280),
            (750, 250),
            (420, 400),
        ]
        textos_botones = ["3", "2", "4", "5", "1"]

        for (x, y), texto in zip(posiciones_comunas, textos_botones):
            btn = tk.Button(
                canvas_mapa,
                text=texto,
                command=lambda n=texto: mostrar_comuna_info(int(n)),
                **estilo_boton_comuna()
            )

            def on_enter(e, b=btn): b.config(bg="#1A7D7D")
            def on_leave(e, b=btn): b.config(bg="#229A9A")
            btn.bind("<Enter>", on_enter)
            btn.bind("<Leave>", on_leave)
            canvas_mapa.create_window(x, y, window=btn)

        # ======= PANEL DE INDICADORES =======
        panel_comunas = tk.Frame(canvas_mapa, bg="#F2F5F7", highlightbackground="#6BB0A8", highlightthickness=5)
        panel_comunas.place(x=1100, y=30, width=300, height=300)

        tk.Frame(panel_comunas, bg="#6BB0A8", height=20).pack(fill="x", pady=0)
        lbl_titulo_comuna = tk.Label(panel_comunas, text="Indicadores", bg="#F2F5F7", font=("Arial", 18, "bold"))
        lbl_titulo_comuna.pack(pady=(10, 5), anchor="center")
        lbl_nombre_comuna = tk.Label(panel_comunas, text="Selecciona una comuna", bg="#F2F5F7", font=("Arial", 12, "bold"))
        lbl_nombre_comuna.pack(pady=(5, 15), anchor="center")

        lbl_poblacion = tk.Label(panel_comunas, text="Población: —", bg="#F2F5F7", font=("Arial", 12))
        lbl_ipm = tk.Label(panel_comunas, text="IPM: —", bg="#F2F5F7", font=("Arial", 12))
        lbl_zonas = tk.Label(panel_comunas, text="Zonas verdes: —", bg="#F2F5F7", font=("Arial", 12))
        for w in (lbl_poblacion, lbl_ipm, lbl_zonas): w.pack(pady=4)

        def mostrar_comuna_info(num):
            data = datos_comunas[num]
            lbl_nombre_comuna.config(text=data["nombre"])
            lbl_poblacion.config(text=f"Población: {data['poblacion']}")
            lbl_ipm.config(text=f"IPM: {data['ipm']}")
            lbl_zonas.config(text=f"Zonas verdes: {data['zonas_verdes']}")
            panel_comunas.comuna_actual = num

        # ======= 🌄 GALERÍA EN EL MISMO SCROLL (estilo moderno) =======
        def abrir_galeria():
            num = getattr(panel_comunas, "comuna_actual", None)
            if num is None:
                tk.messagebox.showinfo("Galería", "Primero selecciona una comuna.")
                return

            datos = datos_comunas[num]

            # Limpiar todo el contenido actual del scroll
            for widget in contenido.winfo_children():
                widget.destroy()

            # Crear frame de galería
            galeria_frame = tk.Frame(contenido, bg="white")
            galeria_frame.pack(fill="both", expand=True)

            # === HEADER ===
            header = tk.Frame(galeria_frame, bg="black", width=1600, height=280)
            header.pack(fill="x")

            try:
                img_header = Image.open("encabezado.png").resize((1600, 280))
                img_header_tk = ImageTk.PhotoImage(img_header)
                lbl_header = tk.Label(header, image=img_header_tk)
                lbl_header.image = img_header_tk
                lbl_header.place(relx=0.5, rely=0.5, anchor="center")
            except:
                lbl_header = tk.Label(header, text="Imagen no disponible", bg="gray", fg="white", font=("Arial", 20))
                lbl_header.place(relx=0.5, rely=0.5, anchor="center")

            # Botón volver (arriba izquierda)
            btn_volver = tk.Button(
                header,
                text="⬅ Volver",
                bg="#1E293B",
                fg="white",
                font=("Segoe UI", 12, "bold"),
                relief="flat",
                padx=15,
                pady=5,
                cursor="hand2",
                command=restaurar_contenido
            )
            btn_volver.place(x=20, y=20)

            # Título centrado sobre el header
            titulo_lbl = tk.Label(
                header,
                text=f"Galería - {datos['nombre']}",
                bg="black",
                fg="white",
                font=("Arial Black", 20, "bold")
            )
            titulo_lbl.place(relx=0.5, rely=0.85, anchor="center")


            # === CONTENIDO DE LA GALERÍA ===
            seccion = tk.Frame(galeria_frame, bg="white")
            seccion.pack(pady=40)

            # ====================================================
            # --- PRIMERA CATEGORÍA ---
            # ====================================================

            tk.Label(
                seccion, text="Momentos de Nuestra Gente",
                font=("Segoe UI", 18, "bold"), bg="white", fg="#1E293B"
            ).grid(row=0, column=0, sticky="w", padx=60, pady=(10, 10))

            frame_carrusel1 = tk.Frame(seccion, bg="white")
            frame_carrusel1.grid(row=1, column=0, columnspan=2, pady=(10, 40))

            fotos1 = datos["fotos"]  # lista de imágenes
            indice_foto1 = 0

            lbl_carrusel1 = tk.Label(frame_carrusel1, bg="white")
            lbl_carrusel1.pack(padx=20, pady=10)

            def mostrar_foto1(idx):
                nonlocal indice_foto1
                indice_foto1 = idx % len(fotos1)
                try:
                    img = Image.open(fotos1[indice_foto1]).resize((600, 300))
                    img_tk = ImageTk.PhotoImage(img)
                    lbl_carrusel1.configure(image=img_tk)
                    lbl_carrusel1.image = img_tk
                except:
                    lbl_carrusel1.configure(text="Imagen no disponible", image="", bg="#EEE", width=80, height=20)

            def anterior1():
                mostrar_foto1(indice_foto1 - 1)

            def siguiente1():
                mostrar_foto1(indice_foto1 + 1)

            btn_izq1 = tk.Button(frame_carrusel1, text="◀", font=("Segoe UI", 16, "bold"),
                                bg="#E5E7EB", fg="#1E293B", width=3, relief="flat", cursor="hand2",
                                command=anterior1)
            btn_der1 = tk.Button(frame_carrusel1, text="▶", font=("Segoe UI", 16, "bold"),
                                bg="#E5E7EB", fg="#1E293B", width=3, relief="flat", cursor="hand2",
                                command=siguiente1)

            btn_izq1.place(x=0, rely=0.5, anchor="w")
            btn_der1.place(relx=1, rely=0.5, anchor="e")

            mostrar_foto1(0)

            # ====================================================
            # --- SEGUNDA CATEGORÍA ---
            # ====================================================

            tk.Label(
                seccion, text="Pulmones Verdes de la Comuna",
                font=("Segoe UI", 18, "bold"), bg="white", fg="#1E293B"
            ).grid(row=2, column=0, sticky="w", padx=60, pady=(10, 10))

            frame_carrusel2 = tk.Frame(seccion, bg="white")
            frame_carrusel2.grid(row=3, column=0, columnspan=2, pady=(10, 40))

            fotos2 = datos["fotos"]  # puedes usar otra lista si quieres distintas imágenes
            indice_foto2 = 0

            lbl_carrusel2 = tk.Label(frame_carrusel2, bg="white")
            lbl_carrusel2.pack(padx=20, pady=10)

            def mostrar_foto2(idx):
                nonlocal indice_foto2
                indice_foto2 = idx % len(fotos2)
                try:
                    img = Image.open(fotos2[indice_foto2]).resize((600, 300))
                    img_tk = ImageTk.PhotoImage(img)
                    lbl_carrusel2.configure(image=img_tk)
                    lbl_carrusel2.image = img_tk
                except:
                    lbl_carrusel2.configure(text="Imagen no disponible", image="", bg="#EEE", width=80, height=20)

            def anterior2():
                mostrar_foto2(indice_foto2 - 1)

            def siguiente2():
                mostrar_foto2(indice_foto2 + 1)

            btn_izq2 = tk.Button(frame_carrusel2, text="◀", font=("Segoe UI", 16, "bold"),
                                bg="#E5E7EB", fg="#1E293B", width=3, relief="flat", cursor="hand2",
                                command=anterior2)
            btn_der2 = tk.Button(frame_carrusel2, text="▶", font=("Segoe UI", 16, "bold"),
                                bg="#E5E7EB", fg="#1E293B", width=3, relief="flat", cursor="hand2",
                                command=siguiente2)

            btn_izq2.place(x=0, rely=0.5, anchor="w")
            btn_der2.place(relx=1, rely=0.5, anchor="e")

            mostrar_foto2(0)

        # ======= 🌍 FUNCIÓN PARA ABRIR GOOGLE MAPS =======
        def abrir_ubicacion():
            num = getattr(panel_comunas, "comuna_actual", None)
            if num is None:
                tk.messagebox.showinfo("Ubicación", "Primero selecciona una comuna.")
                return
            url = datos_comunas[num]["maps"]
            webbrowser.open(url)

        # ======= 📌 BOTONES GALERÍA Y UBICACIÓN =======
        botones_panel = tk.Frame(panel_comunas, bg="#F2F5F7")
        botones_panel.pack(pady=(10, 0), anchor="center")

        gallery_btn = tk.Button(
            botones_panel,
            text="Galería",
            bg="#229A9A",
            fg="white",
            font=("Arial", 12, "bold"),
            relief="groove",
            cursor="hand2",
            command=abrir_galeria,
            padx=10
        )
        gallery_btn.pack(side="left", padx=(0, 10))

        ubicacion_btn = tk.Button(
            botones_panel,
            text="📌",
            bg="#229A9A",
            fg="white",
            font=("Arial", 12, "bold"),
            relief="groove",
            cursor="hand2",
            padx=10,
            command=abrir_ubicacion
        )
        ubicacion_btn.pack(side="left")

        # ======= PANEL DE BOLETINES =======
        panel = tk.Frame(
            canvas_mapa,
            bg="#F2F5F7",
            highlightbackground="#6BB0A8",
            highlightthickness=5,
            bd=0
        )
        panel.place(x=1100, y=350, width=300, height=200)

        barra = tk.Frame(panel, bg="#6BB0A8", height=20)
        barra.pack(fill="x", pady=0)
        barra.pack_propagate(False)

        lbl_anio = tk.Label(panel, text="Año", bg="#F2F5F7", font=("Arial", 12, "bold"))
        lbl_anio.pack(pady=(10, 5), anchor="center")

        combo_anio = ttk.Combobox(panel, values=["2019", "2020", "2021", "2022", "2023", "2024", "2025"], state="readonly")
        combo_anio.pack(pady=5, padx=50, fill="x")

        lbl_boletin = tk.Label(panel, text="Boletines", bg="#F2F5F7", font=("Arial", 12, "bold"))
        lbl_boletin.pack(pady=(15, 5), anchor="center")

        combo_boletin = ttk.Combobox(panel, values=[], state="readonly")
        combo_boletin.pack(pady=5, padx=50, fill="x")

        boletines_por_anio = {
            "2019": ["Boletín 1 - Inicio del proyecto", "Boletín 2 - Diagnóstico inicial"],
            "2020": ["Boletín 1 - Avances del plan", "Boletín 2 - Participación ciudadana"],
            "2021": ["Boletín 1 - Nuevos convenios", "Boletín 2 - Resultados intermedios"],
            "2022": ["Boletín 1 - Infraestructura", "Boletín 2 - Informe final"],
            "2023": ["Boletín 1 - Revisión de indicadores"],
            "2024": ["Boletín 1 - Plan de mejora", "Boletín 2 - Nuevos proyectos"],
            "2025": ["Boletín 1 - Evaluación de impacto"]
        }

        def actualizar_boletines(event):
            anio = combo_anio.get()
            boletines = boletines_por_anio.get(anio, [])
            combo_boletin["values"] = boletines
            if boletines:
                combo_boletin.current(0)
            else:
                combo_boletin.set("")

        combo_anio.bind("<<ComboboxSelected>>", actualizar_boletines)


        # ===================== 📰 SECCIÓN DE NOTICIAS MODERNA =====================
        panel_noticias = tk.Frame(canvas_mapa, bg="#F3F6FC", highlightbackground="#D6E0F5", highlightthickness=1)
        panel_noticias.place(x=40, y=650, width=1450, height=460)

        # --- Título ---
        titulo = tk.Label(
            panel_noticias,
            text="📰 Noticias",
            bg="#F3F6FC",
            fg="black",
            font=("Segoe UI Semibold", 24)
        )
        titulo.pack(anchor="w", padx=50, pady=(15, 5))

        # --- Contenedor del carrusel fijo ---
        frame_slider = tk.Frame(panel_noticias, bg="#F3F6FC")
        frame_slider.pack(fill="both", expand=True, padx=30, pady=(0, 20))

        # --- Datos de ejemplo ---
        noticias = [
            {
                "titulo": "Nuevo laboratorio de IA",
                "descripcion": "Se inauguró el nuevo laboratorio de Inteligencia Artificial en la universidad, equipado con tecnología de vanguardia.",
                "imagen": "mancha_amarilla.png",
                "video": None
            },
            {
                "titulo": "Conferencia de Sostenibilidad",
                "descripcion": "Se transmitió en vivo la conferencia sobre sostenibilidad urbana y cambio climático.",
                "imagen": None,
                "video": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
            },
            {
                "titulo": "Solo texto",
                "descripcion": "Esta noticia no tiene imagen ni video, solo texto descriptivo.",
                "imagen": None,
                "video": None
            },
            {
                "titulo": "Proyecto Verde",
                "descripcion": "Iniciativa ambiental con participación ciudadana.",
                "imagen": "mancha_verde.png",
                "video": "https://www.youtube.com/watch?v=O5m_nKlb6vY"
            }
        ]

        # --- Contenedor donde se mostrará la tarjeta activa ---
        tarjeta_contenedor = tk.Frame(frame_slider, bg="#F3F6FC")
        tarjeta_contenedor.pack(fill="both", expand=True)

        # --- Función para crear una tarjeta ---
        def crear_tarjeta(noticia):
            tarjeta = tk.Frame(
                tarjeta_contenedor,
                bg="#FAFBFF",
                width=1300,
                height=330,
                highlightbackground="#E0E7FF",
                highlightthickness=1,
                relief="flat",
                bd=0
            )
            tarjeta.pack(expand=True)
            tarjeta.pack_propagate(False)

            # --- Fondo del contenido ---
            contenido = tk.Frame(tarjeta, bg="white")
            contenido.place(relx=0, rely=0, relwidth=1, relheight=1)

            # --- Contenedor horizontal (imagen izquierda / texto derecha) ---
            frame_horizontal = tk.Frame(contenido, bg="white")
            frame_horizontal.pack(fill="both", expand=True, padx=40, pady=20)

            # === Columna Izquierda: Imagen ===
            frame_img = tk.Frame(frame_horizontal, bg="white", width=420, height=250)
            frame_img.pack(side="left", padx=10, pady=10)
            frame_img.pack_propagate(False)

            if noticia.get("imagen"):
                try:
                    img = Image.open(noticia["imagen"]).resize((420, 250))
                    img_tk = ImageTk.PhotoImage(img)
                    lbl_img = tk.Label(frame_img, image=img_tk, bg="white")
                    lbl_img.image = img_tk
                    lbl_img.pack(fill="both", expand=True)
                except:
                    tk.Label(frame_img, text="[Imagen no encontrada]", bg="white", fg="gray").pack(expand=True)
            else:
                tk.Label(frame_img, text="📰", font=("Segoe UI", 60), bg="white", fg="#9CA3AF").pack(expand=True)

            # === Columna Derecha: Texto y video ===
            frame_texto = tk.Frame(frame_horizontal, bg="white")
            frame_texto.pack(side="left", fill="both", expand=True, padx=(40, 10))

            lbl_titulo = tk.Label(
                frame_texto,
                text=noticia["titulo"],
                font=("Segoe UI Semibold", 18),
                bg="white",
                fg="#064E3B",
                anchor="w",
                justify="left"
            )
            lbl_titulo.pack(anchor="w")

            lbl_desc = tk.Label(
                frame_texto,
                text=noticia["descripcion"],
                bg="white",
                fg="#4B5563",
                font=("Segoe UI", 12),
                wraplength=700,
                justify="left",
                anchor="w"
            )
            lbl_desc.pack(pady=(10, 15), anchor="w")

            if noticia.get("video"):
                def abrir_video():
                    webbrowser.open(noticia["video"])

                btn_video = tk.Button(
                    frame_texto,
                    text="▶ Ver video",
                    bg="#229A9A",
                    fg="white",
                    font=("Segoe UI Semibold", 12),
                    relief="flat",
                    cursor="hand2",
                    padx=20,
                    pady=5,
                    command=abrir_video
                )
                btn_video.pack(anchor="w")

            return tarjeta

        # --- Navegación ---
        indice_actual = 0
        tarjeta_activa = None  # inicializamos primero como None

        # creamos la primera tarjeta
        tarjeta_activa = crear_tarjeta(noticias[indice_actual])

        def mostrar_tarjeta(nueva_idx):
            nonlocal indice_actual, tarjeta_activa
            # destruimos tarjeta actual si existe
            if tarjeta_activa is not None:
                tarjeta_activa.destroy()
            indice_actual = nueva_idx % len(noticias)
            tarjeta_activa = crear_tarjeta(noticias[indice_actual])
            actualizar_puntos()

        # --- Flechas ---
        def estilo_boton_flecha():
            return {
                "font": ("Segoe UI Symbol", 20),
                "bg": "#F3F4F6",
                "fg": "#1E40AF",
                "activebackground": "#1E40AF",
                "activeforeground": "white",
                "width": 2,
                "relief": "flat",
                "cursor": "hand2",
                "bd": 0
            }

        btn_izq = tk.Button(panel_noticias, text="◀",
                        command=lambda: mostrar_tarjeta(indice_actual - 1),
                        **estilo_boton_flecha())

        btn_der = tk.Button(panel_noticias, text="▶",
                        command=lambda: mostrar_tarjeta(indice_actual + 1),
                        **estilo_boton_flecha())

        btn_izq.place(x=15, rely=0.52, anchor="w")
        btn_der.place(relx=0.985, rely=0.52, anchor="e")

        # --- Indicadores ---
        indicadores = []
        frame_puntos = tk.Frame(panel_noticias, bg="#F3F6FC")
        frame_puntos.pack(pady=(0, 5))

        for i in range(len(noticias)):
            punto = tk.Canvas(frame_puntos, width=14, height=14, bg="#F3F6FC", highlightthickness=0)
            punto.create_oval(3, 3, 11, 11, fill="#CBD5E1", outline="")
            punto.pack(side="left", padx=4)
            indicadores.append(punto)

        def actualizar_puntos():
            for i, punto in enumerate(indicadores):
                color = "#065F46" if i == indice_actual else "#CBD5E1"
                punto.itemconfig(1, fill=color)

        actualizar_puntos()

        # hasta aqui van las noticias 


        # REDES SOCIALES
        # Frame para las imágenes y botones (centrado)
        frame_redes = tk.Frame(canvas_mapa, bg="white")
        frame_redes.place(x=500, y=1200) 

        #imagenes de los logos y las url
        redes_sociales = [
            ("tu-face.png","https://facebook.com", 0, 0 ),
            ("tu-ig.png","https://instagram.com", 0, 1 ),
            ("tu-wsap.png", "https://web.whatsapp.com", 0, 2 ),
            ("tutir.png", "https://twitter.com", 0, 3 ),
        ]
        for archivo_imagen, url, fila, columna in redes_sociales:
            try:
                imagen_pil = Image.open(archivo_imagen).resize((70, 50))
                imagen_tk = ImageTk.PhotoImage(imagen_pil)
                btn = tk.Button(frame_redes, image=imagen_tk, bd=0, command=lambda u=url: webbrowser.open(u))
                btn.image = imagen_tk
                btn.grid(row=fila, column=columna, padx=40)
            except:
                continue
        # hasta aqui van las redes sociales 


    # ======= FUNCIÓN PARA VOLVER DESDE LA GALERÍA =======
    def restaurar_contenido():
        for widget in contenido.winfo_children():
            widget.destroy()
        crear_contenido_principal()

    # Llamamos por primera vez al contenido principal
    crear_contenido_principal()
# hasta aqui va la informacion del boton INICIO


#mostrar la información acerca del proyecto 
def mostrar_proyecto():
    limpiar_contenido()

    # 🖼️ Canvas de fondo
    canvas_mapa = tk.Canvas(contenido, width=1600, height=1400, bg="white", highlightthickness=0)
    canvas_mapa.pack(fill="both", expand=True)

    # Imagen de fondo
    try:
        bg = Image.open("fondo.png").resize((1600, 1500))
        bg_tk = ImageTk.PhotoImage(bg)
        canvas_mapa.bg_tk = bg_tk  # ✅ guardamos referencia
        canvas_mapa.create_image(0, 0, anchor="nw", image=canvas_mapa.bg_tk)
    except Exception as e:
        print("⚠️ No se encontró la imagen de fondo:", e)

    # 🧭 Frame SUPERPUESTO
    frame_superpuesto = tk.Frame(canvas_mapa, bg="white", highlightthickness=0)
    canvas_mapa.create_window(800, 80, window=frame_superpuesto, anchor="n")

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
# hasta aqui va la informacion del acerca del proyecto

#mostrar la informacion de las personas involucradas en el proyecto
def mostrar_quienes():
    limpiar_contenido()
    #🖼️ Fondo principal oscuro dentro del frame scrollable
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
# hasta aqui va la infromacion

#mostrar la información acerca de las comunas 
def mostrar_comunas():
    limpiar_contenido()

    # 🖼️ CANVAS DE FONDO
    canvas_mapa = tk.Canvas(contenido, width=1600, height=2620, bg="white", highlightthickness=0)
    canvas_mapa.pack(fill="both", expand=True)

    # Imagen de fondo
    try:
        bg = Image.open("fondo.png").resize((1600, 3000))
        bg_tk = ImageTk.PhotoImage(bg)
        canvas_mapa.bg_tk = bg_tk  # ✅ guardamos referencia
        canvas_mapa.create_image(0, 0, anchor="nw", image=canvas_mapa.bg_tk)
    except Exception as e:
        print("⚠️ No se encontró la imagen de fondo:", e)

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
# hasta aqui va la informacion de las comunas 


#mostrar la información acerca de las instituciones aliadas 
def mostrar_instituciones():
    limpiar_contenido()
    # 🖼️ Canvas de fondo
    canvas_mapa = tk.Canvas(contenido, width=1600, height=1200, highlightthickness=0)
    canvas_mapa.pack(fill="both", expand=True)

    # Imagen de fondo
    try:
        bg = Image.open("fondo.png").resize((1600, 3000))
        bg_tk = ImageTk.PhotoImage(bg)
        canvas_mapa.bg_tk = bg_tk  # ✅ guardamos referencia
        canvas_mapa.create_image(0, 0, anchor="nw", image=canvas_mapa.bg_tk)
    except Exception as e:
        print("⚠️ No se encontró la imagen de fondo:", e)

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
# hasta aqui va la informacion acerca de las comunas 

#hasta aqui va la informacion para el scroll





#para que los botones funcionen del las opciones funcionen (INICIO, ACERCA DEL PROYECTO, QUIENES SOMOS, COMUNAS, INSTITUCIONES ALIADAS)
def activar_boton(boton):
    """Cambia el color del botón activo."""
    global boton_activo
    # Restaurar los demás
    for b in botones:
        b.config(bg="#E53935", fg="white", relief="flat")
    # Activar el seleccionado
    boton.config(bg="white", fg="#E53935", relief="raised")
    boton_activo = boton

def on_enter(e):
    e.widget.config(bg="white", fg="#E53935")

def on_leave(e):
    if e.widget != boton_activo:
        e.widget.config(bg="#E53935", fg="white")

# Contenedor del menú
contenedor_botones = tk.Frame(linea_roja, bg="#E53935")
contenedor_botones.pack(expand=True)

# Crear los botones
for opcion in opciones:
    b = tk.Button(contenedor_botones, text=opcion, font=("Segoe UI Semibold", 13),
                  fg="white", bg="#E53935", activebackground="white",
                  activeforeground="#E53935", relief="flat", padx=20, pady=10,
                  cursor="hand2", borderwidth=0)
    b.pack(side="left", padx=60)
    b.bind("<Enter>", on_enter)
    b.bind("<Leave>", on_leave)
    botones.append(b)

# Diccionario con las acciones (solo una vez)
acciones = {
    "Inicio": mostrar_inicio,
    "Conoce el proyecto": mostrar_proyecto,
    "Quienes somos": mostrar_quienes,
    "Comunas": mostrar_comunas,
    "Instituciones aliadas": mostrar_instituciones
}
# Asignar comandos una sola vez
for b in botones:
    texto = b.cget("text")
    b.config(command=lambda boton=b, t=texto: [activar_boton(boton), acciones[t]()])
#hasta aqui va la creacion de los botones del menú

# para que se muestre el inicio automanticamente y para que no se trabe los botones 
mostrar_inicio()
activar_boton(botones[0])

ventana.mainloop()