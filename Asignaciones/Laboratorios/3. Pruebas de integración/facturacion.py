"""
facturacion.py (Cálculo del subtotal de una orden)
"""
from menu import obtener_precio
def calcular_subtotal(producto, cantidad):
    if cantidad <= 0:
        raise ValueError("La cantidad debe ser mayor que cero")
    return round(obtener_precio(producto) * cantidad, 2)