def calcular_indice_cosecha():
    try:
        recolectados = float(input("Ingrese la cantidad de frutos recolectados: "))
        producidos = float(input("Ingrese la cantidad de frutos producidos en total: "))
        
        if producidos == 0:
            print("Error: La cantidad producida no puede ser cero.")
            return
            
        indice = (recolectados / producidos) * 100
        print(f"El índice de cosecha es: {indice:.2f}%")
        
    except ValueError:
        print("Error: Ingrese valores numéricos válidos.")

if __name__ == "__main__":
    calcular_indice_cosecha()
