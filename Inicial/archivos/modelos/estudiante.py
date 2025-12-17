"""
Módulo estudiante.

Define la clase Estudiante, que representa a una persona matriculada
en la universidad.
"""

class Estudiante:
    """
    Clase Estudiante.

    Atributos:
        cedula (str): Identificación del estudiante.
        nombre (str): Nombre completo del estudiante.
        correo (str): Correo electrónico institucional.
    """

    def __init__(self, cedula: str, nombre: str, correo: str) -> None:
        self.cedula = cedula
        self.nombre = nombre
        self.correo = correo

    def __str__(self) -> str:
        """
        Representación en texto del estudiante, útil para impresión.
        """
        return f"{self.nombre} (Cédula: {self.cedula})"

    def obtener_contacto(self) -> str:
        """
        Retorna una cadena con el nombre y el correo del estudiante.
        """
        return f"{self.nombre} - {self.correo}"
