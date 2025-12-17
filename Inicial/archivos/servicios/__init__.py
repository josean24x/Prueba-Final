"""
Paquete servicios.

En este paquete se coloca la lógica de negocio del sistema, es decir,
las operaciones que combinan varias entidades (modelos) y utilidades
para resolver necesidades concretas.

En este ejemplo:
- GestorNotas: registra estudiantes, cursos y notas, aplicando reglas
  sencillas de validación.
"""

from .gestor_notas import GestorNotas

__all__ = ["GestorNotas"]