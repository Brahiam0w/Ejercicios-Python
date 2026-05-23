"""
Exposición: Módulo 'math' de la Biblioteca Estándar de Python

Nombre: math
Propósito: Proporciona acceso a las funciones matemáticas definidas por el estándar de C.

Principales funciones:
1. math.sqrt(x): Raíz cuadrada.
2. math.pow(x, y): x elevado a la potencia y.
3. math.ceil(x): Redondeo hacia arriba.
4. math.floor(x): Redondeo hacia abajo.
5. math.pi: Constante pi (3.14159...)
6. math.factorial(x): Factorial de un número.

Ejemplo de uso:
"""

import math

def ejemplo_math():
    num = 16
    print(f"Número: {num}")
    print(f"Raíz cuadrada: {math.sqrt(num)}")
    print(f"Factorial de 5: {math.factorial(5)}")
    print(f"Valor de PI: {math.pi}")
    print(f"Redondeo arriba de 4.2: {math.ceil(4.2)}")

if __name__ == "__main__":
    ejemplo_math()
