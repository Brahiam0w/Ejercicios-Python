from mi_paquete import modulo_base

def main():
    print("Probando la función sumatodo de mi_paquete:")
    resultado = modulo_base.sumatodo(1, 2, 3, 4, 5)
    print(f"La suma de 1,2,3,4,5 es: {resultado}")

if __name__ == "__main__":
    main()
