def calcular_descuentos():
    try:
        n = int(input("Ingrese el número de personas (N): "))
        valor_boleta = 50000  # Valor base de ejemplo
        
        total_recaudado = 0
        total_descontado = 0
        
        for i in range(1, n + 1):
            print(f"\nPersona {i}:")
            estrato = int(input("  Estrato (1 o 2): "))
            edad = int(input("  Edad: "))
            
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
                print("  Sin descuento (estrato mayor a 2)")

            descuento = valor_boleta * descuento_porc
            pago_final = valor_boleta - descuento
            
            total_recaudado += pago_final
            total_descontado += descuento
            
            print(f"  Descuento aplicado: ${descuento:,.0f}")
            print(f"  Valor a pagar: ${pago_final:,.0f}")
            
        print("\n--- RESUMEN FINAL ---")
        print(f"Total recaudado: ${total_recaudado:,.0f}")
        print(f"Total descontado: ${total_descontado:,.0f}")
        
    except ValueError:
        print("Error: Ingrese valores numéricos válidos.")

if __name__ == "__main__":
    calcular_descuentos()
