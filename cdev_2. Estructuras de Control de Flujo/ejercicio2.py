def tabla_multiplicar():
    try:
        num = int(input("Ingrese el número para ver su tabla de multiplicar: "))
        print(f"\nTabla del {num}:")
        for i in range(1, 11):
            print(f"{num} x {i} = {num * i}")
    except ValueError:
        print("Error: Debe ingresar un número entero.")

if __name__ == "__main__":
    tabla_multiplicar()
