def calcular_envio(distancia_km):
    if distancia_km <= 5:
        print("el costo es de $2000")
    else:
        diferencia = distancia_km - 5
        multiplicacion = diferencia * 500
        
