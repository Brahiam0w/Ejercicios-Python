def contar_palabras():
    frase = input("Ingrese una frase: ")
    palabras = frase.split()
    numero_palabras = len(palabras)
    print(f"La frase contiene {numero_palabras} palabras.")

if __name__ == "__main__":
    contar_palabras()
