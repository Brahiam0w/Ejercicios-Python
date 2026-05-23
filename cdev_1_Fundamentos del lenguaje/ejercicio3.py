def mostrar_pares_recursivo(n, actual=1):
    if actual > n:
        return
    if actual % 2 == 0:
        print(actual)
    mostrar_pares_recursivo(n, actual + 1)

# Ejemplo de uso
if __name__ == "__main__":
    numero = 10
    print(f"Números pares entre 1 y {numero}:")
    mostrar_pares_recursivo(numero)
