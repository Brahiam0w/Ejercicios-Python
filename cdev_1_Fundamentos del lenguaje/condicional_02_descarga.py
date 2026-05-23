def calcular_descarga():
    try:
        tamano_archivo = float(input("Ingrese el tamaño del archivo en MB: "))
        conexion = float(input("Ingrese la calidad de su conexión (Mbps): "))
        
        if conexion > 20:
            velocidad = 10
        elif conexion > 5:
            velocidad = 5
        else:
            velocidad = 1
            
        # Tiempo = Tamaño / Velocidad (suponiendo unidades compatibles para el ejercicio)
        tiempo = tamano_archivo / velocidad
        
        print(f"\nCalidad de conexión: {conexion} Mbps")
        print(f"Velocidad de descarga asignada: {velocidad} Mbps")
        print(f"Ancho de banda utilizado: {velocidad} Mbps")
        print(f"Tiempo estimado de descarga: {tiempo:.2f} segundos")
        
    except ValueError:
        print("Error: Ingrese valores válidos.")

if __name__ == "__main__":
    calcular_descarga()
