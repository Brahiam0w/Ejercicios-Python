def estadisticas_numeros():
    sumatoria = 0
    pares = 0
    impares = 0
    mayor = None
    menor = None

    print("Ingrese números (ingrese un número negativo para terminar):")
    
    while True:
        try:
            num = int(input("> "))
            if num < 0:
                break
            
            sumatoria += num
            
            if num % 2 == 0:
                pares += 1
            else:
                impares += 1
                
            if mayor is None or num > mayor:
                mayor = num
            if menor is None or num < menor:
                menor = num
        except ValueError:
            print("Por favor, ingrese un número entero válido.")

    print("\n--- Resultados ---")
    print(f"Sumatoria: {sumatoria}")
    print(f"Cantidad de pares: {pares}")
    print(f"Cantidad de impares: {impares}")
    if mayor is not None:
        print(f"Número mayor: {mayor}")
        print(f"Número menor: {menor}")
    else:
        print("No se ingresaron números positivos.")

if __name__ == "__main__":
    estadisticas_numeros()
