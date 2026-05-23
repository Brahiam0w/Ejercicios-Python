def menu_listas():
    lista = []
    
    while True:
        print("\n--- Aplicaciones con Listas ---")
        print("1. Ingresar lista nueva")
        print("2. Ordenar lista")
        print("3. Promedio lista")
        print("4. Buscar elemento")
        print("5. Salir")
        
        try:
            opcion = int(input("Seleccione una opción: "))
            
            if opcion == 1:
                lista = []
                print("\nIngrese números a la lista (ingrese un número negativo para terminar):")
                while True:
                    num = float(input("> "))
                    if num < 0:
                        break
                    lista.append(num)
                print(f"Lista ingresada: {lista}")
                
            elif opcion == 2:
                if lista:
                    lista.sort()
                    print(f"\nLista ordenada: {lista}")
                else:
                    print("\nLa lista está vacía.")
                    
            elif opcion == 3:
                if lista:
                    promedio = sum(lista) / len(lista)
                    print(f"\nEl promedio de la lista es: {promedio}")
                else:
                    print("\nLa lista está vacía.")
                    
            elif opcion == 4:
                if lista:
                    buscar = float(input("\nIngrese el elemento a buscar: "))
                    cantidad = lista.count(buscar)
                    if cantidad > 0:
                        print(f"El elemento {buscar} se encuentra en la lista y aparece {cantidad} veces.")
                    else:
                        print(f"El elemento {buscar} NO se encuentra en la lista.")
                else:
                    print("\nLa lista está vacía.")
                    
            elif opcion == 5:
                print("\nSaliendo del programa...")
                break
                
            else:
                print("\nOpción no válida. Intente nuevamente.")
                
        except ValueError:
            print("\nError: Por favor, ingrese un valor numérico válido.")

if __name__ == "__main__":
    menu_listas()
