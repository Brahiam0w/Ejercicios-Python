def agregar_una_vez(lista, el):
    try:
        if el in lista:
            # Lanzamos manualmente la excepción ValueError
            raise ValueError(f"Imposible añadir elementos duplicados => [{el}].")
        lista.append(el)
        print(f"Elemento '{el}' añadido con éxito.")
    except ValueError as e:
        print(f"Error: {e}")
    finally:
        print("Gracias por usar este programa")

if __name__ == "__main__":
    mi_lista = ["rojo", "verde", "azul"]
    print(f"Lista inicial: {mi_lista}")
    
    print("\nIntento 1: Añadir 'amarillo'")
    agregar_una_vez(mi_lista, "amarillo")
    
    print("\nIntento 2: Añadir 'rojo'")
    agregar_una_vez(mi_lista, "rojo")
    
    print(f"\nLista final: {mi_lista}")
