def traductor_frutas():
    traducciones = {
        "manzana": "apple",
        "pera": "pear",
        "banano": "banana"
    }
    
    while True:
        fruta = input("\nIngrese nombre de una fruta en español: ").lower()
        
        if fruta in traducciones:
            print(f"Traducción: {traducciones[fruta]}")
        else:
            print("La fruta no se encuentra en el diccionario.")
            desea_agregar = input("¿Desea agregarla? (s/n): ").lower()
            if desea_agregar == 's':
                traduccion = input(f"Ingrese la traducción de '{fruta}' al inglés: ")
                traducciones[fruta] = traduccion
                print("Fruta agregada.")
            else:
                print("Saliendo del traductor...")
                break

if __name__ == "__main__":
    traductor_frutas()
