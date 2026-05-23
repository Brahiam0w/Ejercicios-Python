def control_calidad():
    entrada = input("Ingrese la secuencia de calidad (ej. 110101): ")
    
    if '0' in entrada:
        print("Pieza RECHAZADA. Alerta enviada al operador.")
    else:
        print("Pieza APROBADA. Continuando con la producción.")

if __name__ == "__main__":
    control_calidad()
