def calcular_expresion():
    expresion = input("Ingrese una expresión aritmética (ej. 2 + 3 * 4): ")
    try:
        # La función integrada eval() evalúa una cadena como código Python
        resultado = eval(expresion)
        print(f"El resultado de '{expresion}' es: {resultado}")
    except Exception as e:
        print(f"Error al evaluar la expresión: {e}")

if __name__ == "__main__":
    calcular_expresion()
