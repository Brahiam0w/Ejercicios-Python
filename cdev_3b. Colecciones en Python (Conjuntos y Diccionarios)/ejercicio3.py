def traductor_frutas():
    # Diccionario inicial
    diccionario = {
        "manzana": "apple",
        "pera": "pear",
        "banano": "banana",
        "uva": "grape"
    }
    
    while True:
        fruta = input("\nIngrese el nombre de una fruta en español (o 'salir'): ").lower()
        if fruta == 'salir':
            break
            
        if fruta in diccionario:
            print(f"La traducción de '{fruta}' es: {diccionario[fruta]}")
        else:
            print(f"La fruta '{fruta}' no se encuentra en el traductor.")
            respuesta = input("¿Desea agregarla con su traducción? (s/n): ").lower()
            if respuesta == 's':
                traduccion = input(f"Ingrese la traducción de '{fruta}' al inglés: ").lower()
                diccionario[fruta] = traduccion
                print("¡Fruta agregada con éxito!")
            else:
                print("Terminando el programa...")
                break

if __name__ == "__main__":
    traductor_frutas()
