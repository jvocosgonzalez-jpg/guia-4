def verificar_stock(cantidad_solicitada,stock_disponible):
    if cantidad_solicitada <= stock_disponible:
        return True
    else:
        return False