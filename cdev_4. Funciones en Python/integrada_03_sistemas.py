def conversiones_sistemas():
    try:
        num = int(input("Ingrese un número entero: "))
        
        # Funciones integradas bin(), oct(), hex()
        print(f"Número: {num}")
        print(f"Binario: {bin(num)}")
        print(f"Octal: {oct(num)}")
        print(f"Hexadecimal: {hex(num)}")
        
    except ValueError:
        print("Error: Ingrese un número entero válido.")

if __name__ == "__main__":
    conversiones_sistemas()
