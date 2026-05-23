def numero_a_palabras(numero):
    nombres = {
        '0': 'cero', '1': 'uno', '2': 'dos', '3': 'tres', '4': 'cuatro',
        '5': 'cinco', '6': 'seis', '7': 'siete', '8': 'ocho', '9': 'nueve'
    }
    # Convierte cada dígito del número a su nombre
    digitos = [nombres[d] for d in str(numero) if d in nombres]
    return " - ".join(digitos)

if __name__ == "__main__":
    n = 134
    print(f"Número: {n}")
    print(f"Resultado: {numero_a_palabras(n)}")
