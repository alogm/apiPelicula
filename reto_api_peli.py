import requests
import customtkinter as ctk
from PIL import Image
import io

class CineBot():

    def __init__(self):
        self.url_base = " http://www.omdbapi.com/?i=tt3896198"

    def buscar_pelicula(self, titulo):

        titulo_limpio = titulo.lower().strip()
        if not titulo_limpio:
            return "Por favor, ecribe un titulo de una pelicula."

        url_completa = f"{self.url_base}&apikey=6459597c&t={titulo_limpio}"

        try:

            respuesta = requests.get(url_completa)

            if respuesta.status_code == 200:
                datos = respuesta.json()
                if datos.get("Response") == "False":
                    return f"No encontré la película '{titulo_limpio}'."
                title = datos["Title"]
                year = datos["Year"]
                director = datos["Director"]
                plot = datos["Plot"]
                poster_url = datos.get("Poster", "N/A")
                texto_final = f"🎬 Título: {title}\n📅 Año: {year}\n🎥 Director: {director}\n📝 Sinopsis: {plot}"
                return texto_final, poster_url
            else:
                return f"Error del servidor: {respuesta.status_code}", None
        except requests.exceptions.ConnectionError:
            return "Error de conección. Revisa tu red.", None
        except KeyError:
            return f"No encontramos la pelicua '{titulo_limpio}'", None

mi_pelicula = CineBot()

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

ventana = ctk.CTk()
ventana.title("El amo de las Peliculas")
# Aumentamos un poco el tamaño de la ventana para que quepa la foto
ventana.geometry("450x650")

def accion_buscar(event=None):
    titulo_escrito = caja_texto.get()

    # 1. Atrapamos los dos datos que escupe el motor
    texto, url_poster = mi_pelicula.buscar_pelicula(titulo_escrito)

    # 2. Actualizamos el texto como siempre
    etiqueta_resultado.configure(text=texto)

    # 3. 🌟 LA MAGIA DE LA IMAGEN 🌟
    if url_poster and url_poster != "N/A":
        try:
            # Descargamos la imagen de internet
            respuesta_img = requests.get(url_poster)

            # La convertimos a algo que CustomTkinter pueda leer
            imagen_bytes = Image.open(io.BytesIO(respuesta_img.content))

            # Le damos el tamaño perfecto (ancho, alto)
            imagen_lista = ctk.CTkImage(light_image=imagen_bytes, size=(200, 300))

            # Se la pegamos a la etiqueta (y borramos cualquier texto que tuviera)
            etiqueta_poster.configure(image=imagen_lista, text="")
        except:
            etiqueta_poster.configure(image="", text="❌ Error al cargar la imagen")
    else:
        # Si la peli no tiene póster
        etiqueta_poster.configure(image="", text="🚫 Sin póster disponible")

# --- WIDGETS ---
etiqueta_titulo = ctk.CTkLabel(ventana, text="El Amo de las Películas 🎬", font=("Roboto", 24, "bold"))
etiqueta_titulo.pack(pady=10)

caja_texto = ctk.CTkEntry(ventana, placeholder_text="Matrix, Avengers, Tron...", width=250, height=40, font=("Roboto", 14), justify="center")
caja_texto.pack(pady=10)

boton_buscar = ctk.CTkButton(ventana, text="Buscar Película", font=("Roboto", 14, "bold"), command=accion_buscar)
boton_buscar.pack(pady=10)

# Etiqueta para el TEXTO
etiqueta_resultado = ctk.CTkLabel(ventana, text="Esperando película...", font=("Roboto", 16), text_color="#1DB954", wraplength=400, justify="left")
etiqueta_resultado.pack(pady=10)

# 🌟 NUEVA: Etiqueta exclusiva para la IMAGEN (empieza vacía)
etiqueta_poster = ctk.CTkLabel(ventana, text="")
etiqueta_poster.pack(pady=10)

ventana.bind("<Return>", accion_buscar)
ventana.mainloop()