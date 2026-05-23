def validar_password():
    password_correcto = "sena123"
    intentos_max = 5
    intentos = 0
    
    while intentos < intentos_max:
        ingreso = input("Ingrese el password: ")
        
        if ingreso == password_correcto:
            print("¡Bienvenido al sistema! Acceso concedido.")
            break
        else:
            intentos += 1
            restantes = intentos_max - intentos
            print(f"Password incorrecto. Intentos fallidos: {intentos}/5.")
            if restantes > 0:
                print(f"Te quedan {restantes} intentos.")
            else:
                print("Acceso bloqueado. El programa terminará.")

if __name__ == "__main__":
    validar_password()
