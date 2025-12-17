"""
Paquete interfaz.

Este paquete contiene la capa de interfaz gráfica de usuario (GUI)
para el sistema de notas, implementada con la biblioteca estándar
Tkinter de Python.

La idea es mantener separadas:
- la lógica de negocio (en el paquete 'servicios')
- las entidades o modelos (en el paquete 'modelos')
- y la presentación gráfica (en este paquete 'interfaz').

De esta forma se demuestra una organización limpia por capas.
"""

from .app_tk import AplicacionNotasTk

__all__ = ["AplicacionNotasTk"]