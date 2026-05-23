def diagnostico_anemia():
    try:
        edad_meses = int(input("Ingrese edad en meses: "))
        hemoglobina = float(input("Ingrese nivel de hemoglobina (g%): "))
        sexo = input("Ingrese sexo (m/f): ").lower()
        
        anemia = False
        
        if edad_meses <= 1:
            if hemoglobina < 13: anemia = True
        elif edad_meses <= 6:
            if hemoglobina < 10: anemia = True
        elif edad_meses <= 12:
            if hemoglobina < 11: anemia = True
        elif edad_meses <= 60: # 1 a 5 años
            if hemoglobina < 11.5: anemia = True
        elif edad_meses <= 120: # 5 a 10 años
            if hemoglobina < 12: anemia = True
        elif edad_meses <= 180: # 10 a 15 años
            if hemoglobina < 13: anemia = True
        else: # Mayores de 15 años
            if sexo == 'f':
                if hemoglobina < 12: anemia = True
            else:
                if hemoglobina < 14: anemia = True
                
        if anemia:
            print("\nResultado: POSITIVO para anemia.")
        else:
            print("\nResultado: NEGATIVO para anemia.")
            
    except ValueError:
        print("Error: Ingrese valores válidos.")

if __name__ == "__main__":
    diagnostico_anemia()
