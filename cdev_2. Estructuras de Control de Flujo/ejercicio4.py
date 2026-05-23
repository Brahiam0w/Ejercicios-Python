import random

def juego_dados():
    print("--- Juego del Dado ---")
    print("Reglas: Lanza 10 veces. Si sale un 1, pierdes.")
    
    lanzamientos = 0
    perdio = False
    
    while lanzamientos < 10:
        input(f"\nPresiona Enter para el lanzamiento {lanzamientos + 1}...")
        resultado = random.randint(1, 6)
        print(f"Salió un: {resultado}")
        lanzamientos += 1
        
        if resultado == 1:
            print("¡PERDISTE! Salió el número 1 antes de los 10 lanzamientos.")
            perdio = True
            break
            
    if not perdio:
        print("\n¡GANASTE! Lograste lanzar 10 veces sin que saliera el número 1.")

if __name__ == "__main__":
    juego_dados()
