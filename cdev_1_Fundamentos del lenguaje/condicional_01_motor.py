def control_motor():
    try:
        temp = float(input("Ingrese la temperatura actual de la máquina: "))
        
        if temp > 80:
            print("ALERTA: Temperatura superior a 80 grados. Apagando motor automáticamente.")
            motor_encendido = False
        else:
            print("Temperatura normal. El motor permanece encendido.")
            motor_encendido = True
            
        print(f"Estado del motor: {'Encendido' if motor_encendido else 'Apagado'}")
        
    except ValueError:
        print("Error: Ingrese una temperatura válida.")

if __name__ == "__main__":
    control_motor()
