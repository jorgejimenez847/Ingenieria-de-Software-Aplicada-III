"""
módulo kotowa.py
"""
def calcular_subtotal(items, obtener_precio):
    """
    items: lista de tuplas (codigo, cantidad). Ej: [("CAF01", 2), ("CRO01", 1)]
    obtener_precio(codigo): busca el precio en la base de datos.Devuelve precio,
                            o None si producto no existe.
    Devuelve la suma de precio * cantidad de cada producto.
    """
    subtotal = 0
    for codigo, cantidad in items:
        precio = obtener_precio(codigo)
        if precio is None:
            raise ValueError("Producto no encontrado: " + codigo)
        subtotal = subtotal + precio * cantidad
    return subtotal


def cobrar(total, procesar_pago):
    """
    procesar_pago(total): envía el cobro al banco.
                          Devuelve True si aprueba y False si rechaza.
                          Lanza ConnectionError si no hay conexión.
    Devuelve "APROBADO", "RECHAZADO" o "SIN_CONEXION".
    """
    try:
        aprobado = procesar_pago(total)
    except ConnectionError:
        return "SIN_CONEXION"

    if aprobado:
        return "APROBADO"
    return "RECHAZADO"


if __name__ == "__main__":
    # Demo sin uso de mocks
    catalogo = {"CAF01": 2.50, "LAT01": 3.75, "CRO01": 2.25}

    subtotal = calcular_subtotal([("CAF01", 2), ("CRO01", 1)], catalogo.get)
    print("Subtotal:", subtotal)
    print("Estado:", cobrar(subtotal, lambda total: True))
