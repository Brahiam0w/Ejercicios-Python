def lista_invertida():
    try:
        n = int(input("Ingrese cuántos elementos desea tener en la lista: "))
        lista = []
        for i in range(n):
            elemento = input(f"Ingrese el elemento {i + 1}: ")
            lista.append(elemento)
        
        print(f"\nLista original: {lista}")
        
        # Muestra el contenido invertido usando slicing
        lista_invertida = lista[::-1]
        print(f"Lista invertida: {lista_invertida}")
        
    except ValueError:
        print("Por favor, ingrese un número entero válido.")

if __name__ == "__main__":
    lista_invertida()
