"""
Paquete utils (utilidades).

Este paquete contiene funciones auxiliares, es decir, código de apoyo
que no pertenece directamente a una sola entidad o servicio, pero que
es reutilizable en varias partes del sistema.

Por ejemplo:
- Validaciones de datos
- Conversión de formatos
- Funciones comunes de impresión
"""

from .validaciones import validar_nota

__all__ = ["validar_nota"]