import random

def mostrar_tablero(palabra, letras_adivinadas):
    representacion = ""
    for letra in palabra:
        if letra in letras_adivinadas:
            representacion += letra + " "
        else:
            representacion += "_ "
    return representacion.strip()

def jugar(lista_palabras, intentos_permitidos):
    if not lista_palabras:
        print("\nError: No hay palabras en la lista. Agregue alguna primero.")
        return

    palabra = random.choice(lista_palabras).upper()
    letras_adivinadas = set()
    intentos_fallidos = 0
    
    print("\n--- ¡A Jugar Ahorcado! ---")
    
    while intentos_fallidos < intentos_permitidos:
        tablero = mostrar_tablero(palabra, letras_adivinadas)
        print(f"\nPalabra: {tablero}")
        print(f"Intentos restantes: {intentos_permitidos - intentos_fallidos}")
        
        if "_" not in tablero:
            print(f"¡GANASTE! La palabra era: {palabra}")
            return

        letra = input("Ingrese una letra: ").upper()
        
        if not letra.isalpha() or len(letra) != 1:
            print("Por favor, ingrese una sola letra válida.")
            continue
            
        if letra in letras_adivinadas:
            print(f"Ya habías intentado con la letra '{letra}'.")
            continue
            
        letras_adivinadas.add(letra)
        
        if letra in palabra:
            print(f"¡Bien! La letra '{letra}' está en la palabra.")
        else:
            intentos_fallidos += 1
            print(f"Lo siento, la letra '{letra}' no está.")
            
    print(f"\n¡PERDISTE! Te has quedado sin intentos. La palabra era: {palabra}")

def menu():
    lista_palabras = ["PYTHON", "ALGORITMO", "PROGRAMACION", "SENA"]
    intentos_max = 5
    
    while True:
        print("\n--- MENÚ AHORCADO ---")
        print("1. Agregar Palabra")
        print("2. Configurar Intentos")
        print("3. Jugar")
        print("4. Salir")
        
        try:
            opcion = input("Seleccione una opción: ")
            
            if opcion == '1':
                nueva = input("Ingrese la nueva palabra: ").strip()
                if nueva:
                    lista_palabras.append(nueva)
                    print("Palabra agregada.")
                else:
                    print("Palabra no válida.")
                    
            elif opcion == '2':
                intentos_max = int(input("Ingrese el número de equivocaciones permitidas: "))
                print(f"Configurado a {intentos_max} intentos.")
                
            elif opcion == '3':
                jugar(lista_palabras, intentos_max)
                
            elif opcion == '4':
                print("Saliendo...")
                break
            else:
                print("Opción no válida.")
                
        except ValueError:
            print("Error: Ingrese un valor numérico donde corresponda.")
        except Exception as e:
            print(f"Error inesperado: {e}")

if __name__ == "__main__":
    menu()
