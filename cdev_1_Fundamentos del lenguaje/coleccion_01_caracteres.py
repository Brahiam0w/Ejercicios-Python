def caracteres_diferentes():
    frase = input("Ingrese una frase: ")
    # El conjunto (set) solo guarda elementos únicos
    caracteres = set(frase)
    print(f"Caracteres diferentes presentes: {caracteres}")

if __name__ == "__main__":
    caracteres_diferentes()
