def calcular_nota_final():
    try:
        print("--- Cálculo de Nota Final de Matemáticas ---")
        p1 = float(input("Calificación parcial 1: "))
        p2 = float(input("Calificación parcial 2: "))
        p3 = float(input("Calificación parcial 3: "))
        ef = float(input("Calificación examen final: "))
        tf = float(input("Calificación trabajo final: "))
        
        promedio_parciales = (p1 + p2 + p3) / 3
        nota_final = (promedio_parciales * 0.55) + (ef * 0.30) + (tf * 0.15)
        
        print(f"\nPromedio de parciales (55%): {promedio_parciales:.2f}")
        print(f"Nota Final: {nota_final:.2f}")
        
    except ValueError:
        print("Error: Ingrese notas válidas.")

if __name__ == "__main__":
    calcular_nota_final()
