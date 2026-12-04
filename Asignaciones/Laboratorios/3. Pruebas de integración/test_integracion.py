"""
pytest test_integracion.py --cov=caja --cov-report=term-missing -v
# test_integracion.py
# Integrantes: Jorge Jiménez y Luis Gonzalez
"""
import pytest
from caja import cobrar
# compra exitosa
def test_cobrar_cafes_con_cambio():
    # 4 x Café americano = 10.00 ; ITBMS = 0.70 ; total = 10.70 ; cambio = 20.00 - 10.70
    assert cobrar("Café americano", 4, 20.00) == 9.30
    
# PARTES DEL 6
def test_cobrar_te_chai1():
    assert cobrar("Té chai", 2, 10.00) == 3.58

def test_cobrar_te_chai2():
    assert cobrar("Té chai", 2, 6.42) == 0.00

def test_cobrar_capuchino():
    with pytest.raises(ValueError, match="Efectivo insuficiente"):
        cobrar("Capuchino", 1, 3.00)
    
# PARTE DEL 7
def test_producto_inexistente():
    with pytest.raises(ValueError, match="no existe"):
        cobrar("Pizza", 1, 10.00)
        
# PARTES DEL 8

#CP6
def test_cantidad_invalida():
    with pytest.raises(ValueError, match="La cantidad debe ser mayor que cero"):
        cobrar("Café americano", 0, 10.00)

#CP7
def test_efectivo_insuficiente():
    with pytest.raises(ValueError, match="Efectivo insuficiente"):
        cobrar("Té chai", 2, 6.41)
    
#CP8
def test_caso_propio():
    assert cobrar("Capuchino", 30, 121.00) == 0.62