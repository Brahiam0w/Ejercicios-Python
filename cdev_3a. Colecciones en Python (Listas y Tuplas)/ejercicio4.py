def frase_a_tupla():
    frase = input("Ingrese una frase: ")
    
    # Quitar todos los espacios de la frase
    frase_sin_espacios = frase.replace(" ", "")
    
    # Convertir a tupla (cada carácter será un elemento)
    tupla = tuple(frase_sin_espacios)
    
    print(f"\nFrase original: '{frase}'")
    print(f"Tupla resultante: {tupla}")

if __name__ == "__main__":
    frase_a_tupla()
