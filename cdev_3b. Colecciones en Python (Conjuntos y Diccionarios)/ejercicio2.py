def inscripciones_deportivas():
    futbol = set()
    baloncesto = set()
    
    while True:
        nombre = input("\nNombre del estudiante (o 'fin' para terminar): ")
        if nombre.lower() == 'fin':
            break
            
        print(f"¿En qué deporte desea inscribir a {nombre}?")
        print("1. Fútbol")
        print("2. Baloncesto")
        print("3. Ambos")
        
        opcion = input("Seleccione (1, 2 o 3): ")
        if opcion == '1':
            futbol.add(nombre)
        elif opcion == '2':
            baloncesto.add(nombre)
        elif opcion == '3':
            futbol.add(nombre)
            baloncesto.add(nombre)
        else:
            print("Opción no válida.")

    print("\n--- Listados Deportivos ---")
    print(f"Inscritos en Fútbol: {futbol}")
    print(f"Inscritos en Baloncesto: {baloncesto}")
    print(f"Inscritos en AMBOS deportes: {futbol.intersection(baloncesto)}")
    print(f"Todos los estudiantes inscritos: {futbol.union(baloncesto)}")
    print(f"Inscritos en SOLO UN deporte: {futbol.symmetric_difference(baloncesto)}")

if __name__ == "__main__":
    inscripciones_deportivas()
