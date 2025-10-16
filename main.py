# Archivo: main.py (modulo principal del software)
#* IMPORTACIONES DE BIBLIOTACAS
#** Bicliotecas de Python:
from colorama import Fore

#*** Versión del Software:
#**** Establecer version:
VERSION = "0.0.0"  # last-update: candidatos de edicion.
#**** Mostrar version en consola:
print(f"{Fore.CYAN}Combinador Estados de Carga - {Fore.YELLOW}Versión {VERSION}" + Fore.RESET)

#*** Lanzando Ventana Principal del Software:
if __name__ == "__main__":
    #**** Importar Ventanta Principal:
    from GUI.core.ventana_principal.ventana_principal import VentanaPrincipal
    #**** Crear Vetana Principal:
    app = VentanaPrincipal(version=VERSION)
    #**** Ejecutar Ventana Principal:
    app.mainloop()