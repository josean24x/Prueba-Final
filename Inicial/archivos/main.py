"""
Archivo principal (main.py) del sistema de notas.

Este archivo actúa como punto de entrada del programa.
Su responsabilidad es:
- Crear una instancia de GestorNotas.
- Registrar algunos estudiantes y cursos.
- Matricular estudiantes y asignar notas.
- Mostrar resultados en consola.

La lógica de negocio y las entidades NO se definen aquí;
solo se utilizan. Esto demuestra el beneficio de organizar
el código en paquetes y módulos.
"""

from servicios import GestorNotas

def main() -> None:
    # Crear el gestor de notas
    gestor = GestorNotas()

    # Registrar estudiantes
    est1 = gestor.registrar_estudiante("101010101", "Ana López", "ana.lopez@upi.ac.cr")
    est2 = gestor.registrar_estudiante("202020202", "Carlos Pérez", "carlos.perez@upi.ac.cr")

    # Registrar cursos
    curso1 = gestor.registrar_curso("90301", "Programación II", 4)
    curso2 = gestor.registrar_curso("90310", "Estructuras de Datos", 3)

    # Matricular estudiantes en cursos
    gestor.matricular_estudiante_en_curso(est1.cedula, curso1.codigo)
    gestor.matricular_estudiante_en_curso(est1.cedula, curso2.codigo)
    gestor.matricular_estudiante_en_curso(est2.cedula, curso1.codigo)

    # Asignar notas
    gestor.asignar_nota(est1.cedula, curso1.codigo, 95.0)
    gestor.asignar_nota(est1.cedula, curso2.codigo, 82.5)
    gestor.asignar_nota(est2.cedula, curso1.codigo, 61.0)

    # Imprimir resúmenes
    gestor.imprimir_resumen_estudiante(est1.cedula)
    print()
    gestor.imprimir_resumen_estudiante(est2.cedula)

if __name__ == "__main__":
    main()
