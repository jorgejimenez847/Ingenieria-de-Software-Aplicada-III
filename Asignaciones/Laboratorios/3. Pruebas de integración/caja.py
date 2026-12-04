"""
caja.py (Cobro de una orden,incluye ITBMS)
"""
from facturacion import calcular_subtotal
ITBMS = 0.07 # 7 %
def cobrar(producto, cantidad, efectivo):
    """Calcula el total con ITBMS y devuelve el cambio."""
    subtotal = calcular_subtotal(producto, cantidad)
    itbms = round(subtotal * ITBMS, 2)
    total = round(subtotal + itbms, 2)
    if efectivo < total:
        raise ValueError("Efectivo insuficiente")
    return round(efectivo - total, 2)