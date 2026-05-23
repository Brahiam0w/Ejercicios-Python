def letras_coincidentes():
    f1 = input("Ingrese la primera frase: ")
    f2 = input("Ingrese la segunda frase: ")
    
    coincidencias = []
    longitud_minima = min(len(f1), len(f2))
    
    for i in range(longitud_minima):
        if f1[i] == f2[i]:
            coincidencias.append(f1[i])
            
    print(f"\nLetras que coinciden en la misma posición: {coincidencias}")

if __name__ == "__main__":
    letras_coincidentes()
