def gestion_estudiantes():
    # Usaremos un diccionario donde la clave es el ID
    estudiantes = {}
    
    print("--- Registro de 5 Estudiantes ---")
    for i in range(5):
        print(f"\nDatos del Estudiante {i+1}:")
        id_est = input("ID: ")
        nombre = input("Nombre: ")
        edad = input("Edad: ")
        nota = input("Nota: ")
        
        # Guardamos un diccionario interno para cada estudiante
        estudiantes[id_est] = {
            "nombre": nombre,
            "edad": edad,
            "nota": nota
        }
        
    print("\n--- (a) Información de todos los estudiantes ---")
    for id_est, datos in estudiantes.items():
        print(f"ID: {id_est} | Nombre: {datos['nombre']} | Edad: {datos['edad']} | Nota: {datos['nota']}")
        
    print("\n--- (b) Consulta por ID ---")
    busqueda = input("Ingrese el ID del estudiante a consultar: ")
    if busqueda in estudiantes:
        datos = estudiantes[busqueda]
        print(f"Resultado: Nombre: {datos['nombre']}, Edad: {datos['edad']}, Nota: {datos['nota']}")
    else:
        print("El ID ingresado no corresponde a ningún estudiante.")

if __name__ == "__main__":
    gestion_estudiantes()
