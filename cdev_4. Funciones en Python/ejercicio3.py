def mostrar_pares_recursivo(n, actual=1):
    # Función recursiva que muestra pares entre 1 y n
    if actual > n:
        return
    if actual % 2 == 0:
        print(actual)
    mostrar_pares_recursivo(n, actual + 1)

if __name__ == "__main__":
    limite = 15
    print(f"Pares entre 1 y {limite}:")
    mostrar_pares_recursivo(limite)
