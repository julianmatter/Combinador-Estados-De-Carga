# Modulo:Ventana Principal Design, creado para Crear clase Ventana Principal y su diseño de interfaz

#* IMPORTACIONES DE BIBLIOTACAS
#** Bicliotecas de Python:
import customtkinter as ctk
import tkinter.messagebox as mbox
#** Modulos Propios:
#**** Controladores:
# from GUI.controllers.ctrl_ventana_principal import ControladorVentanaPrincipal
#**** Utilidades:
from GUI.utils.util_ventana import centrar_ventana
from BACKEND.utils.util_exceptions import safe_call


#* Clase "Ventana Principal":
class VentanaPrincipal(ctk.CTk):
    #* Metodo Constructor de la clase:
    def __init__(self, version):
        super().__init__()
        #*** Inicializacion del Sistema:
        #**** Variables de la Ventana Principal:
        self._inicializar_variables()                   # Inicializa variables de control principales
        #**** Componentes Principales de la Interfaz:
        self._inicializar_interfaz(version)             # Configura toda la UI
        #**** Vincular Controladores:
        self._vincular_controladores()                  # Vincular Controladores
        #**** Configurar Modo de la Interfaz:
        self.actualizar()
    
    
    #* METODOS PÚBLICOS GENERALES:
    #** Metodo para actualizar la Ventana Principal:
    def actualizar(self):
        """
        Actualiza la Ventana Principal
        """
        pass
    
    #** Metodo para mostrar footer en interfaz
    @safe_call()
    def mostrar_footer(self, texto: str, color_texto: str = "#888888", color_fondo: str = "transparent"):
        """
        Muestra el footer con el texto especificado en la ventana.
        Args:
            texto (str): Texto a mostrar en el footer.
            color_texto (str, opcional): Color del texto en formato hex. 
                                        Por defecto "#888888" (gris).
        """
        texto = "  " + texto + "  "
        self.footer.configure(text=texto, text_color=color_texto, fg_color =color_fondo)
        self.footer.place(x=0, rely=1.0, anchor="sw")
    
    #** Metodo para ocultar footer en interfaz:
    @safe_call()
    def ocultar_footer(self):
        """
        Oculta el footer de la ventana.
        """
        self.footer.place_forget()
    
    #** Metodo para mostrar mensaje:
    @safe_call()
    def mostrar_mensaje(self, texto: str, tipo: str = "info", titulo: str = None):
        """
        Muestra un mensaje emergente según el tipo indicado.
        Args:
            texto (str): Mensaje a mostrar.
            tipo (str): 'info', 'error', 'advertencia'
            titulo (str): Título del mensaje. Si no se especifica, se asigna por defecto según el tipo.
        """
        if tipo == "error":
            titulo = titulo or "Error"
            mbox.showerror(titulo, texto)
        elif tipo in ("advertencia", "warning"):
            titulo = titulo or "Advertencia"
            mbox.showwarning(titulo, texto)
        else:
            titulo = titulo or "Información"
            mbox.showinfo(titulo, texto)
    
    
    #* METODOS PRIVADOS:
    #** Metodo para iniciar variables de control principales:
    def _inicializar_variables(self):
        """
        Inicializa variables de la ventana principal.
        """
        pass
    
    #** Metodo para iniciar componentes de la interfaz grafica:
    def _inicializar_interfaz(self, version):
        """
        Agrupa todos los pasos necesarios para armar la interfaz inicial:
        - Configuración de ventana
        - Creación de botón principal.
        """
        #*** Configuración General de la Ventana:
        #**** Configuracion General de la Ventana:
        self.__config_window(version)
        #**** Configuracion General del Grid:
        # implementar a futuro.
        # #*** Configuración del Cuerpo Principal:
        # self.__config_cuerpo_principal()
    
    #** Metodo para vincular controladores:
    def _vincular_controladores(self):
        """
        Vincular controladores de la ventna principal.
        """
        #*** Ventana Principal:
        self.__vincular_ctrl_ventana_ppal()
    
    
    #* METODOS AUXILIARES:
    #** Metodo de Configuracion de la Ventana Principal:
    def __config_window(self, version):
        """
        Configura las propiedades iniciales de la ventana principal del programa.
        """
        #*** Titulo de la Ventana Grafica:
        ctk.set_appearance_mode("light")
        self.title(f"Combinador Estados de Carga {version}")
        #*** Icono de la Ventana Grafica:
        # self.iconbitmap(r"resources\images\flexio.ico")
        #*** Dimensiones de la Ventana:
        ancho, alto = 1200, 700
        centrar_ventana(self, ancho, alto)
        #*** Bloquear redimensionameinto:
        self.resizable(False, False)
        
    #** Metodo de Configuracion del Cuerpo Principal:
    def __config_cuerpo_principal(self):
        """
        Crea el cuerpo principal de la interfaz con un solo botón centrado.
        """
        #*** Frame contenedor central
        frame_central = ctk.CTkFrame(self, fg_color="transparent")
        frame_central.pack(expand=True)
        #*** Botón principal
        self.boton_procesar = ctk.CTkButton(
            master=frame_central,
            text="Procesar",
            width=200,
            height=50,
            font=("Arial", 16, "bold"),
            corner_radius=12,
            fg_color="#2E86DE",      # azul moderno
            hover_color="#1B4F72",   # azul más oscuro al pasar el mouse
        )
        self.boton_procesar.pack(pady=10)

    #** Metodo para configurar footer de la ventana principal:
    def __config_footer(self):
        """
        Crea un footer discreto en la parte inferior izquierda de la ventana principal.
        Por defecto está oculto, y se puede mostrar/ocultar dinámicamente.
        """
        self.footer = ctk.CTkLabel(
            master=self,
            text="",  # Texto inicial vacío
            font=("Segoe UI", 9, "italic"),
            text_color="#888888",
            fg_color="transparent",
            anchor="w"
        )
    
    #** Vincular Controladores Cuerpo Principal:
    def __vincular_ctrl_ventana_ppal(self):
        """
        Crea la instancia del controlador principal y vincula sus métodos con los widgets.
        """
        pass
        # #*** Crear instancia del controlador
        # self.ctrl_ventana_ppal = ControladorVentanaPrincipal(self)
        # #*** Vincular botón principal al método del controlador
        # self.boton_procesar.configure(
        #     command=self.ctrl_ventana_ppal.procesar
        # )
