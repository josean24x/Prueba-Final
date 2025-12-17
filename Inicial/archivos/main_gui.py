"""
Archivo principal para la interfaz gráfica (GUI) del sistema de notas.

Al ejecutar este archivo se abre una ventana Tkinter que permite:
- Registrar estudiantes y cursos.
- Matricular estudiantes en cursos.
- Asignar notas.
- Ver un resumen de notas por estudiante.

La lógica de negocio sigue estando en el paquete 'servicios',
y los modelos en el paquete 'modelos'. Aquí solo se arranca la GUI.
"""

from interfaz import AplicacionNotasTk


def main() -> None:
    app = AplicacionNotasTk()
    app.mainloop()


if __name__ == "__main__":
    main()
