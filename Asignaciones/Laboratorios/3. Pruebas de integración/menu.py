"""
menu.py (Menú de Kotowa Coffee House)
"""
PRODUCTOS = ["Café americano", "Capuchino", "Té chai"]
PRECIOS = [2.50, 3.75, 3.00]
def obtener_precio(producto):
    #Devuelve el precio de un producto del menú
    if producto not in PRODUCTOS:
        raise ValueError("Producto no existe en el menú")
    posicion = PRODUCTOS.index(producto)
    return PRECIOS[posicion]