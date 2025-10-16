
#* IMPORATCION DE BIBLIOTECAS:
#** Modulos de Python:
from colorama import Fore
from PIL import ImageTk, Image
from customtkinter import CTkImage
#** Modulos Propios:

#* Funcion para tomar imagenes y escalarlas a otro tamaño.
def leer_imagen(imagen,size):
    try:
        #*** Si la imagen base proviene de un directorio:
        if isinstance(imagen, str):
            img_pil = Image.open(imagen)
        #*** Si la imagen base esta en formato PIL
        else:
            img_pil = imagen
        return ImageTk.PhotoImage(img_pil.resize(size, Image.BOX))
    except Exception as e:
        print(Fore.RED + f"[ERROR] No se pudo cargar la imagen {imagen}: {e}" + Fore.RESET)


#* Funcion para leer imagenes como CTKImage:
def leer_ctk_imagen(ruta, size):
    """
    Carga una imagen y la convierte en un objeto CTkImage redimensionado.
    Parámetros:
    - ruta (str): Ruta a la imagen.
    - size (tuple): Tamaño deseado en formato (ancho, alto).
    Retorna:
    - CTkImage o None si falla.
    """
    try:
        imagen = Image.open(ruta)
        imagen_redimensionada = imagen.resize(size, Image.BOX)
        return CTkImage(light_image=imagen_redimensionada, size=size)
    except Exception as e:
        print(Fore.RED + f"[ERROR] No se pudo cargar la imagen '{ruta}': {e}" + Fore.RESET)
        return None
