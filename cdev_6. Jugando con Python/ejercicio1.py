import random

def obtener_opcion_usuario():
    while True:
        print("\nElija su jugada:")
        print("1. Piedra")
        print("2. Papel")
        print("3. Tijera")
        opcion = input("Seleccione (1, 2 o 3): ")
        if opcion == '1': return "Piedra"
        if opcion == '2': return "Papel"
        if opcion == '3': return "Tijera"
        print("Opción no válida.")

def obtener_opcion_computadora():
    opciones = ["Piedra", "Papel", "Tijera"]
    return random.choice(opciones)

def determinar_ganador(usuario, compu):
    if usuario == compu:
        return "Empate"
    
    reglas = {
        "Piedra": "Tijera",
        "Tijera": "Papel",
        "Papel": "Piedra"
    }
    
    if reglas[usuario] == compu:
        return "Usuario"
    else:
        return "Computadora"

def jugar():
    print("--- Piedra, Papel o Tijera ---")
    while True:
        usuario = obtener_opcion_usuario()
        compu = obtener_opcion_computadora()
        
        print(f"\nUsted eligió: {usuario}")
        print(f"La computadora eligió: {compu}")
        
        resultado = determinar_ganador(usuario, compu)
        
        if resultado == "Empate":
            print("¡Es un empate! Volviendo a jugar...")
        elif resultado == "Usuario":
            print("¡FELICIDADES! Ganaste.")
            break
        else:
            print("LO SIENTO. La computadora gana.")
            break

if __name__ == "__main__":
    jugar()
