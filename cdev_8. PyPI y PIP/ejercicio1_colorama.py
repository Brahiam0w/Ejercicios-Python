"""
Ejercicio: Uso de paquetes externos desde PyPI

Paquete elegido: colorama
Utilidad: Permite imprimir texto con colores y estilos en la terminal de manera multiplataforma.
Instalación: pip install colorama
"""

import sys
import subprocess

# Intentamos importar colorama, si no está, damos la instrucción
try:
    from colorama import Fore, Back, Style, init
    # Inicializamos colorama
    init(autoreset=True)
except ImportError:
    print("El paquete 'colorama' no está instalado.")
    print("Por favor, ejecute: pip install colorama")
    sys.exit()

def demostrar_colores():
    print(Fore.RED + "Este texto es rojo")
    print(Fore.GREEN + "Este texto es verde")
    print(Fore.BLUE + "Este texto es azul")
    print(Back.YELLOW + Fore.BLACK + "Este texto tiene fondo amarillo")
    print(Style.BRIGHT + "Este texto está en negrita/brillante")
    print("Volvemos al texto normal gracias a autoreset=True")

if __name__ == "__main__":
    print("--- Demostración de Colorama ---")
    demostrar_colores()
