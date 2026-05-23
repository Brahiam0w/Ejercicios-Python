def sumar(*args):
    try:
        return sum(args)
    except TypeError:
        return "Error: Todos los argumentos deben ser numéricos."

def restar(num1, num2):
    try:
        return num1 - num2
    except TypeError:
        return "Error: Los argumentos deben ser numéricos."

def multiplicar(*args):
    try:
        if not args: return 0
        res = 1
        for n in args:
            res *= n
        return res
    except TypeError:
        return "Error: Todos los argumentos deben ser numéricos."

def dividir(num1, num2):
    try:
        return num1 / num2
    except ZeroDivisionError:
        return "Error: No es posible dividir por cero."
    except TypeError:
        return "Error: Los argumentos deben ser numéricos."

def operacion(num1, oper, num2):
    try:
        if oper == "+": return sumar(num1, num2)
        if oper == "-": return restar(num1, num2)
        if oper == "*": return multiplicar(num1, num2)
        if oper == "/": return dividir(num1, num2)
        return "Error: Operador no válido."
    except Exception as e:
        return f"Error: {e}"
