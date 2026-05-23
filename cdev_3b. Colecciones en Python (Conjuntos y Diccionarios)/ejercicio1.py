def caracteres_unicos():
    frase = input("Ingrese una frase: ")
    # Usamos set para obtener caracteres únicos automáticamente
    caracteres = set(frase)
    print(f"\nCaracteres diferentes encontrados: {caracteres}")
    print(f"Total de caracteres diferentes: {len(caracteres)}")

if __name__ == "__main__":
    caracteres_unicos()
