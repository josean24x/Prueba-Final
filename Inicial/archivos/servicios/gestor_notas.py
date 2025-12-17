"""
Módulo gestor_notas.

Implementa la clase GestorNotas, responsable de coordinar el registro
de estudiantes, cursos y notas. Esta clase utiliza:
- las entidades del paquete modelos
- las funciones de validación del paquete utils
"""

from modelos import Estudiante, Curso, Registro
from utils import validar_nota

class GestorNotas:
    """
    Clase GestorNotas.

    Administra colecciones de estudiantes, cursos y registros.
    No interactúa directamente con el usuario; solo ofrece métodos
    para gestionar los datos de forma consistente.
    """

    def __init__(self) -> None:
        # Diccionarios para acceso rápido por clave
        self.estudiantes: dict[str, Estudiante] = {}  # clave: cédula
        self.cursos: dict[str, Curso] = {}            # clave: código de curso

        # Lista de registros (relación estudiante-curso-nota)
        self.registros: list[Registro] = []

    # -----------------------------
    # Gestión de estudiantes
    # -----------------------------
    def registrar_estudiante(self, cedula: str, nombre: str, correo: str) -> Estudiante:
        """
        Crea un nuevo estudiante y lo almacena en el sistema.

        Si ya existe un estudiante con la misma cédula, lo retorna
        sin crear uno nuevo (política sencilla para este ejemplo).
        """
        if cedula in self.estudiantes:
            return self.estudiantes[cedula]

        estudiante = Estudiante(cedula, nombre, correo)
        self.estudiantes[cedula] = estudiante
        return estudiante

    # -----------------------------
    # Gestión de cursos
    # -----------------------------
    def registrar_curso(self, codigo: str, nombre: str, creditos: int) -> Curso:
        """
        Crea un nuevo curso y lo almacena en el sistema.

        Si ya existe un curso con el mismo código, lo retorna
        sin crear uno nuevo.
        """
        if codigo in self.cursos:
            return self.cursos[codigo]

        curso = Curso(codigo, nombre, creditos)
        self.cursos[codigo] = curso
        return curso

    # -----------------------------
    # Gestión de registros y notas
    # -----------------------------
    def matricular_estudiante_en_curso(self, cedula: str, codigo_curso: str) -> Registro:
        """
        Crea un registro que relaciona a un estudiante con un curso.

        Lanza ValueError si el estudiante o el curso no existen.
        """
        if cedula not in self.estudiantes:
            raise ValueError(f"No existe un estudiante con cédula {cedula}")
        if codigo_curso not in self.cursos:
            raise ValueError(f"No existe un curso con código {codigo_curso}")

        estudiante = self.estudiantes[cedula]
        curso = self.cursos[codigo_curso]

        registro = Registro(estudiante, curso)
        self.registros.append(registro)
        return registro

    def asignar_nota(self, cedula: str, codigo_curso: str, nota: float) -> None:
        """
        Asigna una nota a un estudiante en un curso específico.

        Primero valida la nota usando utils.validaciones.validar_nota.
        Luego busca el registro correspondiente y actualiza la nota.
        """
        if not validar_nota(nota):
            raise ValueError(f"La nota {nota} está fuera del rango permitido")

        registro = self._buscar_registro(cedula, codigo_curso)
        if registro is None:
            raise ValueError("No se encontró un registro para ese estudiante y curso")

        registro.asignar_nota(nota)

    def _buscar_registro(self, cedula: str, codigo_curso: str) -> Registro | None:
        """
        Método interno (convención por el guion bajo inicial) para
        buscar un registro por cédula y código de curso.
        """
        for registro in self.registros:
            if (registro.estudiante.cedula == cedula and
                    registro.curso.codigo == codigo_curso):
                return registro
        return None

    # -----------------------------
    # Consultas
    # -----------------------------
    def obtener_registros_estudiante(self, cedula: str) -> list[Registro]:
        """
        Retorna todos los registros (cursos y notas) de un estudiante específico.
        """
        return [
            r for r in self.registros
            if r.estudiante.cedula == cedula
        ]

    def imprimir_resumen_estudiante(self, cedula: str) -> None:
        """
        Imprime en consola un resumen de los cursos y notas del estudiante.

        Esta función se usa a modo de demostración para ver el resultado
        de la organización en módulos y paquetes.
        """
        if cedula not in self.estudiantes:
            print(f"No existe un estudiante con cédula {cedula}")
            return

        estudiante = self.estudiantes[cedula]
        print(f"Resumen de notas para: {estudiante}")

        registros = self.obtener_registros_estudiante(cedula)
        if not registros:
            print("No tiene cursos matriculados.")
            return

        for registro in registros:
            estado = "Aprobado" if registro.esta_aprobado() else "Reprobado"
            nota_str = "Sin nota" if registro.nota is None else f"{registro.nota}"
            print(f"  - {registro.curso.codigo} {registro.curso.nombre}: {nota_str} ({estado})")
