# Integrante/s: Jorge Javier Jiménez Ruiz (Solo)
# (El compañero que hiba a trabajar con ya le habian dicho que se hiciera con otro)

import pytest
from unittest.mock import Mock
from kotowa import calcular_subtotal, cobrar

# CP1: Compra de un solo producto
def test_subtotal_tres_unidades():
    # Arrange
    obtener_precio = Mock(return_value=2.50)

    # Act
    resultado = calcular_subtotal([("CAF01", 3)], obtener_precio)

    # Assert
    assert resultado == 7.50
    obtener_precio.assert_called_once_with("CAF01")


# CP2: Producto que no existe
def test_producto_no_existe():
    # Arrange
    obtener_precio = Mock(return_value=None)

    # Act + Assert
    with pytest.raises(ValueError, match="Producto no encontrado: DES01"):
        calcular_subtotal([("DES01", 1)], obtener_precio)

    obtener_precio.assert_called_once_with("DES01")


# CP3: Pago aprobado
def test_pago_aprobado():
    # Arrange
    procesar_pago = Mock(return_value=True)

    # Act
    resultado = cobrar(10.00, procesar_pago)

    # Assert
    assert resultado == "APROBADO"
    procesar_pago.assert_called_once_with(10.00)


# CP4: Pago rechazado
def test_pago_rechazado():
    # Arrange
    procesar_pago = Mock(return_value=False)

    # Act
    resultado = cobrar(10.00, procesar_pago)

    # Assert
    assert resultado == "RECHAZADO"
    procesar_pago.assert_called_once_with(10.00)


# CP5: Banco sin conexión
def test_banco_sin_conexion():
    # Arrange
    procesar_pago = Mock(side_effect=ConnectionError("Banco sin conexión"))

    # Act
    resultado = cobrar(10.00, procesar_pago)

    # Assert
    assert resultado == "SIN_CONEXION"
    procesar_pago.assert_called_once_with(10.00)
