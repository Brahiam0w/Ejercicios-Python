import calculadora

def main():
    while True:
        print("\n--- MENÚ CALCULADORA ---")
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Operación")
        print("6. Salir")
        
        try:
            opcion = input("Seleccione una opción: ")
            
            if opcion == '6':
                print("Saliendo...")
                break
                
            if opcion in ['1', '3']:
                nums = input("Ingrese los números separados por espacio: ").split()
                lista_nums = [float(x) for x in nums]
                if opcion == '1':
                    print(f"Resultado: {calculadora.sumar(*lista_nums)}")
                else:
                    print(f"Resultado: {calculadora.multiplicar(*lista_nums)}")
                    
            elif opcion in ['2', '4']:
                n1 = float(input("Ingrese el primer número: "))
                n2 = float(input("Ingrese el segundo número: "))
                if opcion == '2':
                    print(f"Resultado: {calculadora.restar(n1, n2)}")
                else:
                    print(f"Resultado: {calculadora.dividir(n1, n2)}")
                    
            elif opcion == '5':
                n1 = float(input("Ingrese el primer número: "))
                op = input("Ingrese el operador (+, -, *, /): ")
                n2 = float(input("Ingrese el segundo número: "))
                print(f"Resultado: {calculadora.operacion(n1, op, n2)}")
            else:
                print("Opción no válida.")
                
        except ValueError:
            print("Error: Debe ingresar valores numéricos.")
        except Exception as e:
            print(f"Error inesperado: {e}")

if __name__ == "__main__":
    main()
