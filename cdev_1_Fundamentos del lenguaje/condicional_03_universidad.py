def descuento_matricula():
    try:
        valor_base = float(input("Ingrese el valor de la matrícula: "))
        estrato = int(input("Ingrese el estrato (1 o 2): "))
        edad = int(input("Ingrese la edad: "))
        
        descuento_porc = 0
        if estrato == 1:
            if edad < 18:
                descuento_porc = 0.20
            else:
                descuento_porc = 0.15
        elif estrato == 2:
            if edad < 18:
                descuento_porc = 0.10
            else:
                descuento_porc = 0.05
        else:
            print("Sin descuento para estratos superiores a 2.")
            
        descuento = valor_base * descuento_porc
        total = valor_base - descuento
        
        print(f"\nValor matrícula: ${valor_base:,.0f}")
        print(f"Descuento ({descuento_porc*100}%): ${descuento:,.0f}")
        print(f"Total a pagar: ${total:,.0f}")
        
    except ValueError:
        print("Error: Ingrese valores válidos.")

if __name__ == "__main__":
    descuento_matricula()
