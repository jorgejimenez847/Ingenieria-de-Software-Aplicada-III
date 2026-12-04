# Integrantes:
# Jorge Jiménez (4-826-874)
# James Rico (4-822-2027)

import pytest
from salud import clasificar_glucemia, clasificar_colesterol, calcular_ldl

# Pruebas de glucemia
# Caso normal: Glucosa de 117
def test_glucemiaNormal():
    glucosa = 117
    resultado = clasificar_glucemia(glucosa)
    assert resultado == "Prediabetes"

# Caso frontera: Glucosa de 126
def test_glucemiaFrontera():
    glucosa = 126
    resultado = clasificar_glucemia(glucosa)
    assert resultado == "Diabetes"

# Caso de error: Glucosa de 0
def test_glucemiaError():
    glucosa = 0
    with pytest.raises(ValueError):
        clasificar_glucemia(glucosa)

# Pruebas de colesterol
# Caso normal: Colesterol de 220
def test_colesterolNormal():
    colesterol = 220
    resultado = clasificar_colesterol(colesterol)
    assert resultado == "Límite alto"

# Caso frontera: Colesterol de 240
def test_colesterolFrontera():
    colesterol = 240
    resultado = clasificar_colesterol(colesterol)
    assert resultado == "Alto"

# Caso de error: Colesterol de 0
def test_colesterolError():
    colesterol = 0
    with pytest.raises(ValueError):
        clasificar_colesterol(colesterol)

# Pruebas de LDL
# Caso normal: LDL de 120
def test_ldlNormal():
    colesterol = 200
    hdl = 50
    trigliceridos = 150
    resultado = calcular_ldl(colesterol, hdl, trigliceridos)
    assert resultado == 120.0

# Caso frontera: Trigliceridos de 400
def test_ldlFrontera():
    colesterol = 200
    hdl = 50
    trigliceridos = 400
    with pytest.raises(ValueError):
        calcular_ldl(colesterol, hdl, trigliceridos)

# Caso de error: Colesterol de 0
def test_ldlError():
    colesterol = 0
    hdl = 50
    trigliceridos = 150
    with pytest.raises(ValueError):
        calcular_ldl(colesterol, hdl, trigliceridos)
        

# Pruebas adicionales
# Glucosa de 99
def test_glucemiaOTRO1():
    glucosa = 99
    resultado = clasificar_glucemia(glucosa)
    assert resultado == "Normal"

# Colesterol de 199
def test_colesterolOTRO2():
    colesterol = 199
    resultado = clasificar_colesterol(colesterol)
    assert resultado == "Deseable"
