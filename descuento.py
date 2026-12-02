def aplicar_cupon(monto_total,codigo_cupon):
    
    if codigo == "PROA2026" or codigo == "proa2026":
        monto_total = monto_total - monto_total * 0.15
    elif codigo == "PROAPROA" or codigo == "proaproa":
         monto_total = monto_total - monto_total * 0.25
    elif codigo == "BELGRANO" or codigo == "belgrano":
        monto_total = monto_total - monto_total * 0.50
    else:
        print("el codigo ingresado es incorrecto")
    return monto_total


