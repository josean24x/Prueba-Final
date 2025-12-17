"""
Módulo registro.

Define la clase Registro, que representa la matrícula de un estudiante
en un curso con una nota asociada.
"""

from .estudiante import Estudiante
from .curso import Curso

class Registro:
    """
    Clase Registro.

    Relaciona un Estudiante con un Curso y una nota final.

    Atributos:
        estudiante (Estudiante): Estudiante matriculado.
        curso (Curso): Curso en el que está matriculado.
        nota (float | None): Nota final del estudiante en el curso.
    """

    def __init__(self, estudiante: Estudiante, curso: Curso, nota: float | None = None) -> None:
        self.estudiante = estudiante
        self.curso = curso
        self.nota = nota  # Puede comenzar sin nota (None)

    def asignar_nota(self, nota: float) -> None:
        """
        Asigna o modifica la nota del estudiante en el curso.
        No valida rangos; esa responsabilidad se delega a la capa de servicios.
        """
        self.nota = nota

    def esta_aprobado(self, nota_minima: float = 70.0) -> bool:
        """
        Determina si el estudiante aprobó el curso según una nota mínima.
        Si no hay nota registrada, retorna False.
        """
        if self.nota is None:
            return False
        return self.nota >= nota_minima

    def __str__(self) -> str:
        """
        Representación en texto del registro.
        """
        nota_str = "Sin nota" if self.nota is None else f"Nota: {self.nota}"
        return f"{self.estudiante.nombre} en {self.curso.codigo} - {nota_str}"
