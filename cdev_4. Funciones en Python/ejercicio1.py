def clasificar_numeros(lista):
    # Devuelve dos listas ordenadas: pares e impares
    pares = sorted([n for n in lista if n % 2 == 0])
    impares = sorted([n for n in lista if n % 2 != 0])
    return pares, impares

if __name__ == "__main__":
    datos = [10, 5, 2, 8, 3, 7, 1]
    p, i = clasificar_numeros(datos)
    print(f"Original: {datos}")
    print(f"Pares: {p}")
    print(f"Impares: {i}")
