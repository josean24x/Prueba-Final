"""
Módulo curso.

Define la clase Curso, que representa una asignatura de la universidad.
"""

class Curso:
    """
    Clase Curso.

    Atributos:
        codigo (str): Código del curso (por ejemplo, 90301).
        nombre (str): Nombre del curso.
        creditos (int): Cantidad de créditos del curso.
    """

    def __init__(self, codigo: str, nombre: str, creditos: int) -> None:
        self.codigo = codigo
        self.nombre = nombre
        self.creditos = creditos

    def __str__(self) -> str:
        """
        Representación en texto del curso, útil para impresión.
        """
        return f"{self.codigo} - {self.nombre} ({self.creditos} créditos)"
