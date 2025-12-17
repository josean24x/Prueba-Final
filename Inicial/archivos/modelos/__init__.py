"""
Paquete modelos.

Este paquete agrupa las clases que representan las entidades
principales del sistema de gestión de notas:

- Estudiante
- Curso
- Registro (relación estudiante-curso-nota)

El objetivo de este archivo __init__.py es:
1) Indicar que 'modelos' es un paquete de Python.
2) Controlar qué clases se exponen cuando se importa el paquete
   usando 'from modelos import ...'.
"""

# Importación relativa de las clases desde los módulos internos
from .estudiante import Estudiante
from .curso import Curso
from .registro import Registro

# __all__ define explícitamente qué nombres se "exportan" cuando se usa:
#   from modelos import *
# y también sirve como documentación de la interfaz pública del paquete.
__all__ = ["Estudiante", "Curso", "Registro"]