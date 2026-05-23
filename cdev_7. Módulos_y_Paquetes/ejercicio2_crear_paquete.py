# Paquete de ejemplo para el Ejercicio 2
# Estructura:
# mi_paquete/
#    __init__.py
#    utilidades.py

import os

def crear_estructura():
    base = "cdev_7. Módulos_y_Paquetes/mi_paquete"
    if not os.path.exists(base):
        os.makedirs(base)
    
    # Archivo __init__.py para marcarlo como paquete
    with open(f"{base}/__init__.py", "w") as f:
        f.write("# Archivo de inicialización del paquete\n")
        
    # Archivo utilidades.py con alguna función
    with open(f"{base}/utilidades.py", "w") as f:
        f.write("def saludar(nombre):\n    return f'Hola {nombre}, bienvenido al paquete.'\n")

    print(f"Estructura de paquete creada en {base}")

if __name__ == "__main__":
    crear_estructura()
