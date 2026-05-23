import random

def adivinar_numero():
    numero_secreto = random.randint(0, 10)
    intentos_max = 3
    intentos = 0
    
    print("--- Juego: Adivina el Número (0-10) ---")
    print(f"Tienes {intentos_max} oportunidades.")
    
    while intentos < intentos_max:
        try:
            apuesta = int(input(f"\nIntento {intentos + 1}: Ingrese su número: "))
            
            if apuesta == numero_secreto:
                print(f"¡FELICIDADES! Adivinaste el número {numero_secreto}.")
                return
            else:
                print("Incorrecto.")
                intentos += 1
                if intentos < intentos_max:
                    print(f"Te quedan {intentos_max - intentos} intentos.")
                    
        except ValueError:
            print("Error: Ingrese un número entero.")
            
    print(f"\n¡GAME OVER! Perdiste. El número era {numero_secreto}.")

if __name__ == "__main__":
    adivinar_numero()
    # Pausa para que el .exe no se cierre inmediatamente al terminar
    input("\nPresione Enter para salir...")
