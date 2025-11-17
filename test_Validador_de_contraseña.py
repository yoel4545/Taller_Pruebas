import pytest
from Validador_de_contraseña import validar_contraseña

# PRUEBAS DE CAJA NEGRA
def test_particion_equivalencia_valida():
    """Partición válida: cumple todas las reglas"""
    assert validar_contraseña("Abc12345") == True

def test_particion_equivalencia_invalida():
    """Partición inválida: no cumple alguna regla"""
    assert validar_contraseña("abc123") == False

def test_valores_limite_longitud():
    """Valores límite en longitud (7 vs 8 caracteres)"""
    assert validar_contraseña("Abc1234") == False   # 7 chars
    assert validar_contraseña("Abc12345") == True   # 8 chars

# PRUEBAS DE CAJA BLANCA
def test_cobertura_ramas():
    """Cubre todas las ramas del código"""
    # Rama 1: longitud insuficiente
    assert validar_contraseña("A1") == False
    
    # Rama 2: sin mayúsculas
    assert validar_contraseña("abcdefg1") == False
    
    # Rama 3: sin números
    assert validar_contraseña("Abcdefgh") == False
    
    # Rama 4: todas las condiciones OK
    assert validar_contraseña("Abc12345") == True

# PRUEBAS UNITARIAS
def test_contraseña_vacia():
    """Caso especial: contraseña vacía"""
    assert validar_contraseña("") == False

def test_contraseña_con_caracteres_especiales():
    """Contraseña con caracteres especiales válida"""
    assert validar_contraseña("Abc123!@") == True