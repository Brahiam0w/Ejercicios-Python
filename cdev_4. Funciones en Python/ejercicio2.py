def frecuencia_letras(palabra):
    # Devuelve un diccionario con la frecuencia de cada letra
    frecuencia = {}
    for letra in palabra:
        if letra != " ":
            frecuencia[letra] = frecuencia.get(letra, 0) + 1
    return frecuencia

if __name__ == "__main__":
    p = "programacion"
    res = frecuencia_letras(p)
    print(f"Palabra: {p}")
    print(f"Frecuencia: {res}")
