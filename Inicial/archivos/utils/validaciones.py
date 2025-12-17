"""
Módulo validaciones.

Incluye funciones para validar datos básicos, como rangos de notas.
"""

def validar_nota(nota: float, minimo: float = 0.0, maximo: float = 100.0) -> bool:
    """
    Verifica si una nota está dentro del rango permitido.

    Parámetros:
        nota (float): Nota que se desea validar.
        minimo (float): Valor mínimo permitido (incluido).
        maximo (float): Valor máximo permitido (incluido).

    Retorna:
        bool: True si la nota está en el rango [minimo, maximo], False en caso contrario.
    """
    return minimo <= nota <= maximo
