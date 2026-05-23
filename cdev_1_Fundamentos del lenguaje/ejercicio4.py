def numero_a_letras(numero):
    nombres = {
        '0': 'cero', '1': 'uno', '2': 'dos', '3': 'tres', '4': 'cuatro',
        '5': 'cinco', '6': 'seis', '7': 'siete', '8': 'ocho', '9': 'nueve'
    }
    # Convertimos a string y mapeamos cada dígito
    partes = [nombres[digito] for digito in str(numero)]
    return " - ".join(partes)

# Ejemplo de uso
if __name__ == "__main__":
    num = 134
    resultado = numero_a_letras(num)
    print(f"Número: {num}")
    print(f"Texto: {resultado}")
