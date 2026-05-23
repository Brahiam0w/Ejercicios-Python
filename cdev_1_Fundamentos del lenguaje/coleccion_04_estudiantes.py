def registro_estudiantes():
    estudiantes = []
    
    print("Registro de 5 estudiantes:")
    for i in range(5):
        print(f"\nEstudiante {i+1}:")
        id_est = input("  ID: ")
        nombre = input("  Nombre: ")
        edad = input("  Edad: ")
        nota = input("  Nota: ")
        
        estudiantes.append({
            "id": id_est,
            "nombre": nombre,
            "edad": edad,
            "nota": nota
        })
        
    print("\n--- Listado de Estudiantes ---")
    for est in estudiantes:
        print(est)
        
    id_buscar = input("\nIngrese ID del estudiante a consultar: ")
    encontrado = False
    for est in estudiantes:
        if est["id"] == id_buscar:
            print(f"Información: {est}")
            encontrado = True
            break
    if not encontrado:
        print("Estudiante no encontrado.")

if __name__ == "__main__":
    registro_estudiantes()
