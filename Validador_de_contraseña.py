def validar_contraseña(contraseña):
    """
    Valida si una contraseña cumple con los requisitos:
    - Al menos 8 caracteres
    - Al menos una mayúscula
    - Al menos un número
    """
    if len(contraseña) < 8:
        return False
    if not any(c.isupper() for c in contraseña):
        return False
    if not any(c.isdigit() for c in contraseña):
        return False
    return True