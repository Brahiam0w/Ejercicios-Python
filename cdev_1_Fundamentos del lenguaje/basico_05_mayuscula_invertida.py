def transformar_frase():
    frase = input("Ingrese una frase: ")
    # Mayúscula sostenida e invertida
    resultado = frase.upper()[::-1]
    print(f"Resultado: {resultado}")

if __name__ == "__main__":
    transformar_frase()
