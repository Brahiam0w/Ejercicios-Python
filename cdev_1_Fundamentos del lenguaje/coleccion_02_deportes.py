def inscripcion_deportes():
    futbol = set()
    baloncesto = set()
    
    while True:
        nombre = input("Nombre del estudiante (o 'fin' para terminar): ")
        if nombre.lower() == 'fin': break
        
        deporte = input(f"¿Inscribir a {nombre} en Futbol (f), Baloncesto (b) o Ambos (fb)? ").lower()
        if 'f' in deporte: futbol.add(nombre)
        if 'b' in deporte: baloncesto.add(nombre)
        
    print(f"\nInscritos en Futbol: {futbol}")
    print(f"Inscritos en Baloncesto: {baloncesto}")
    print(f"Inscritos en AMBOS: {futbol.intersection(baloncesto)}")
    print(f"Todos los inscritos: {futbol.union(baloncesto)}")
    print(f"Inscritos en SOLO UN deporte: {futbol.symmetric_difference(baloncesto)}")

if __name__ == "__main__":
    inscripcion_deportes()
