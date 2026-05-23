def consultar_posicion():
    lista = [10, 20, 30, 40, 50]
    print(f"Lista disponible: {lista}")
    
    while True:
        try:
            pos = int(input("Ingrese la posición que desea consultar: "))
            # Intentamos acceder a la posición
            valor = lista[pos]
            print(f"El valor en la posición {pos} es: {valor}")
            # Si llegamos aquí, la ejecución fue exitosa y podemos salir del ciclo
            break
            
        except ValueError:
            print("Error: Debe ingresar un número entero para la posición.")
        except IndexError:
            print(f"Error: La posición ingresada está fuera de rango. Rango válido: 0 a {len(lista)-1}")
        except Exception as e:
            print(f"Ocurrió un error inesperado: {type(e).__name__} - {e}")

if __name__ == "__main__":
    consultar_posicion()
