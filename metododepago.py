def calcular_recargo(monto_actual,metodo_pago):
    if metodo_pago == "tarjeta":
        monto_actual=monto_actual + monto_actual* 0.10
    elif metodo_pago == "efectivo":
        monto_actual=monto_actual - monto_actual * 0.15
    elif metodo_pago == "transferencia":
        print("no hay recargo")
    return monto_actual

    