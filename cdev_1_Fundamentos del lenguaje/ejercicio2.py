def contar_letras(palabra):
    frecuencia = {}
    for letra in palabra:
        frecuencia[letra] = frecuencia.get(letra, 0) + 1
    return frecuencia

# Ejemplo de uso
if __name__ == "__main__":
    palabra = "servicio"
    resultado = contar_letras(palabra)
    print(f"Palabra: {palabra}")
    print(f"Resultado: {resultado}")
