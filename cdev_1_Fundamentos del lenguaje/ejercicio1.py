def clasificar_numeros(lista):
    pares = sorted([n for n in lista if n % 2 == 0])
    impares = sorted([n for n in lista if n % 2 != 0])
    return pares, impares

# Ejemplo de uso
if __name__ == "__main__":
    numeros = [5, 2, 9, 1, 6, 4, 8, 3, 7]
    p, i = clasificar_numeros(numeros)
    print(f"Original: {numeros}")
    print(f"Pares: {p}")
    print(f"Impares: {i}")
