def menor_mayor_lista():
    try:
        entrada = input("Ingrese una lista de números separados por espacio: ")
        lista = [float(x) for x in entrada.split()]
        
        if not lista:
            print("La lista está vacía.")
            return
            
        # Funciones integradas min() y max()
        print(f"Lista: {lista}")
        print(f"Valor menor: {min(lista)}")
        print(f"Valor mayor: {max(lista)}")
        
    except ValueError:
        print("Error: Ingrese solo números válidos.")

if __name__ == "__main__":
    menor_mayor_lista()
