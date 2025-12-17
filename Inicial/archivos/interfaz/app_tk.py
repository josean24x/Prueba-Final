"""
Módulo app_tk.

Define la clase AplicacionNotasTk, que construye una interfaz gráfica
básica para gestionar estudiantes, cursos y notas utilizando Tkinter.

La GUI se conecta con la lógica de negocio a través de la clase
GestorNotas del paquete 'servicios'.
"""

import tkinter as tk
from tkinter import ttk, messagebox

from servicios import GestorNotas


class AplicacionNotasTk(tk.Tk):
    """
    Ventana principal del sistema de notas utilizando Tkinter.

    Esta clase hereda de tk.Tk (la ventana raíz de Tkinter) y:
    - crea un GestorNotas para manejar los datos,
    - define formularios para registrar estudiantes y cursos,
    - permite matricular estudiantes en cursos,
    - asigna notas y muestra un resumen por estudiante.
    """

    def __init__(self) -> None:
        super().__init__()

        # Configuración básica de la ventana
        self.title("Sistema de Notas - UPI")
        self.geometry("800x500")

        # Instancia de la capa de servicios
        self.gestor = GestorNotas()

        # Widgets de la interfaz
        self._crear_widgets()

    def _crear_widgets(self) -> None:
        """
        Crea y organiza todos los elementos gráficos (widgets) de la ventana.
        Se utilizan varios marcos (frames) para separar visualmente las secciones.
        """
        # Frame para registrar estudiantes
        frame_estudiante = ttk.LabelFrame(self, text="Registro de estudiante")
        frame_estudiante.pack(fill="x", padx=10, pady=5)

        ttk.Label(frame_estudiante, text="Cédula:").grid(row=0, column=0, padx=5, pady=2, sticky="e")
        ttk.Label(frame_estudiante, text="Nombre:").grid(row=0, column=2, padx=5, pady=2, sticky="e")
        ttk.Label(frame_estudiante, text="Correo:").grid(row=1, column=0, padx=5, pady=2, sticky="e")

        self.entry_cedula = ttk.Entry(frame_estudiante, width=18)
        self.entry_nombre = ttk.Entry(frame_estudiante, width=25)
        self.entry_correo = ttk.Entry(frame_estudiante, width=30)

        self.entry_cedula.grid(row=0, column=1, padx=5, pady=2)
        self.entry_nombre.grid(row=0, column=3, padx=5, pady=2)
        self.entry_correo.grid(row=1, column=1, columnspan=3, padx=5, pady=2, sticky="we")

        btn_registrar_est = ttk.Button(
            frame_estudiante, text="Registrar estudiante",
            command=self._registrar_estudiante
        )
        btn_registrar_est.grid(row=2, column=0, columnspan=4, padx=5, pady=5)

        # Frame para registrar cursos
        frame_curso = ttk.LabelFrame(self, text="Registro de curso")
        frame_curso.pack(fill="x", padx=10, pady=5)

        ttk.Label(frame_curso, text="Código:").grid(row=0, column=0, padx=5, pady=2, sticky="e")
        ttk.Label(frame_curso, text="Nombre:").grid(row=0, column=2, padx=5, pady=2, sticky="e")
        ttk.Label(frame_curso, text="Créditos:").grid(row=1, column=0, padx=5, pady=2, sticky="e")

        self.entry_codigo_curso = ttk.Entry(frame_curso, width=18)
        self.entry_nombre_curso = ttk.Entry(frame_curso, width=25)
        self.entry_creditos_curso = ttk.Entry(frame_curso, width=5)

        self.entry_codigo_curso.grid(row=0, column=1, padx=5, pady=2)
        self.entry_nombre_curso.grid(row=0, column=3, padx=5, pady=2)
        self.entry_creditos_curso.grid(row=1, column=1, padx=5, pady=2, sticky="w")

        btn_registrar_curso = ttk.Button(
            frame_curso, text="Registrar curso",
            command=self._registrar_curso
        )
        btn_registrar_curso.grid(row=2, column=0, columnspan=4, padx=5, pady=5)

        # Frame para matrícula y asignación de notas
        frame_matricula = ttk.LabelFrame(self, text="Matrícula y notas")
        frame_matricula.pack(fill="x", padx=10, pady=5)

        ttk.Label(frame_matricula, text="Estudiante (cédula):").grid(row=0, column=0, padx=5, pady=2, sticky="e")
        ttk.Label(frame_matricula, text="Curso (código):").grid(row=0, column=2, padx=5, pady=2, sticky="e")
        ttk.Label(frame_matricula, text="Nota:").grid(row=1, column=0, padx=5, pady=2, sticky="e")

        self.combo_estudiantes = ttk.Combobox(frame_matricula, state="readonly", width=20)
        self.combo_cursos = ttk.Combobox(frame_matricula, state="readonly", width=20)
        self.entry_nota = ttk.Entry(frame_matricula, width=10)

        self.combo_estudiantes.grid(row=0, column=1, padx=5, pady=2)
        self.combo_cursos.grid(row=0, column=3, padx=5, pady=2)
        self.entry_nota.grid(row=1, column=1, padx=5, pady=2, sticky="w")

        btn_matricular = ttk.Button(
            frame_matricula, text="Matricular estudiante",
            command=self._matricular_estudiante
        )
        btn_matricular.grid(row=2, column=0, columnspan=2, padx=5, pady=5, sticky="we")

        btn_asignar_nota = ttk.Button(
            frame_matricula, text="Asignar nota",
            command=self._asignar_nota
        )
        btn_asignar_nota.grid(row=2, column=2, columnspan=2, padx=5, pady=5, sticky="we")

        # Frame para resumen de notas
        frame_resumen = ttk.LabelFrame(self, text="Resumen por estudiante")
        frame_resumen.pack(fill="both", expand=True, padx=10, pady=5)

        ttk.Label(frame_resumen, text="Estudiante (cédula):").grid(row=0, column=0, padx=5, pady=2, sticky="e")

        self.combo_estudiantes_resumen = ttk.Combobox(frame_resumen, state="readonly", width=20)
        self.combo_estudiantes_resumen.grid(row=0, column=1, padx=5, pady=2)

        btn_ver_resumen = ttk.Button(
            frame_resumen, text="Ver resumen",
            command=self._ver_resumen
        )
        btn_ver_resumen.grid(row=0, column=2, padx=5, pady=2)

        # Cuadro de texto para mostrar el resumen
        self.text_resumen = tk.Text(frame_resumen, height=10, wrap="word")
        self.text_resumen.grid(row=1, column=0, columnspan=3, padx=5, pady=5, sticky="nsew")

        # Permitir que el cuadro de texto se expanda
        frame_resumen.rowconfigure(1, weight=1)
        frame_resumen.columnconfigure(1, weight=1)

    # ------------------------------------------------------------------
    # Métodos auxiliares de actualización de combos
    # ------------------------------------------------------------------
    def _actualizar_listas(self) -> None:
        """
        Actualiza las listas desplegables (combobox) con las cédulas de
        estudiantes y códigos de curso disponibles en el GestorNotas.
        """
        cedulas = list(self.gestor.estudiantes.keys())
        codigos = list(self.gestor.cursos.keys())

        self.combo_estudiantes["values"] = cedulas
        self.combo_estudiantes_resumen["values"] = cedulas
        self.combo_cursos["values"] = codigos

    # ------------------------------------------------------------------
    # Acciones de los botones
    # ------------------------------------------------------------------
    def _registrar_estudiante(self) -> None:
        """
        Lee los datos de los campos de estudiante, llama al GestorNotas
        para registrar y actualiza las listas. Muestra mensajes claros
        ante errores o éxito.
        """
        cedula = self.entry_cedula.get().strip()
        nombre = self.entry_nombre.get().strip()
        correo = self.entry_correo.get().strip()

        if not cedula or not nombre or not correo:
            messagebox.showwarning("Datos incompletos", "Debe completar todos los campos del estudiante.")
            return

        self.gestor.registrar_estudiante(cedula, nombre, correo)

        # Limpiar campos
        self.entry_cedula.delete(0, tk.END)
        self.entry_nombre.delete(0, tk.END)
        self.entry_correo.delete(0, tk.END)

        # Actualizar listas y notificar
        self._actualizar_listas()
        messagebox.showinfo("Estudiante registrado", f"Se registró correctamente a {nombre}.")

    def _registrar_curso(self) -> None:
        """
        Lee los datos de los campos de curso, llama al GestorNotas
        para registrar y actualiza las listas.
        """
        codigo = self.entry_codigo_curso.get().strip()
        nombre = self.entry_nombre_curso.get().strip()
        creditos_str = self.entry_creditos_curso.get().strip()

        if not codigo or not nombre or not creditos_str:
            messagebox.showwarning("Datos incompletos", "Debe completar todos los campos del curso.")
            return

        try:
            creditos = int(creditos_str)
        except ValueError:
            messagebox.showerror("Créditos inválidos", "Los créditos deben ser un número entero.")
            return

        self.gestor.registrar_curso(codigo, nombre, creditos)

        # Limpiar campos
        self.entry_codigo_curso.delete(0, tk.END)
        self.entry_nombre_curso.delete(0, tk.END)
        self.entry_creditos_curso.delete(0, tk.END)

        # Actualizar listas y notificar
        self._actualizar_listas()
        messagebox.showinfo("Curso registrado", f"Se registró correctamente el curso {codigo}.")

    def _matricular_estudiante(self) -> None:
        """
        Matricula al estudiante seleccionado en el curso seleccionado.
        Usa el GestorNotas y muestra mensajes apropiados.
        """
        cedula = self.combo_estudiantes.get().strip()
        codigo = self.combo_cursos.get().strip()

        if not cedula or not codigo:
            messagebox.showwarning("Selección requerida", "Debe seleccionar un estudiante y un curso.")
            return

        try:
            self.gestor.matricular_estudiante_en_curso(cedula, codigo)
        except ValueError as e:
            messagebox.showerror("Error al matricular", str(e))
            return

        messagebox.showinfo("Matrícula exitosa", f"Se matriculó a {cedula} en el curso {codigo}.")

    def _asignar_nota(self) -> None:
        """
        Asigna una nota al estudiante y curso seleccionados, validando
        el rango de la nota mediante la función validar_nota.
        """
        cedula = self.combo_estudiantes.get().strip()
        codigo = self.combo_cursos.get().strip()
        nota_str = self.entry_nota.get().strip()

        if not cedula or not codigo or not nota_str:
            messagebox.showwarning("Datos incompletos", "Debe seleccionar estudiante, curso y escribir una nota.")
            return

        try:
            nota = float(nota_str)
        except ValueError:
            messagebox.showerror("Nota inválida", "La nota debe ser un número.")
            return

        try:
            self.gestor.asignar_nota(cedula, codigo, nota)
        except ValueError as e:
            messagebox.showerror("Error al asignar nota", str(e))
            return

        self.entry_nota.delete(0, tk.END)
        messagebox.showinfo("Nota asignada", f"Se asignó la nota {nota} a {cedula} en {codigo}.")

    def _ver_resumen(self) -> None:
        """
        Genera un resumen de cursos y notas para el estudiante
        seleccionado y lo muestra en el cuadro de texto.
        """
        cedula = self.combo_estudiantes_resumen.get().strip()
        if not cedula:
            messagebox.showwarning("Selección requerida", "Debe seleccionar un estudiante.")
            return

        if cedula not in self.gestor.estudiantes:
            messagebox.showerror("No encontrado", "El estudiante seleccionado no existe.")
            return

        estudiante = self.gestor.estudiantes[cedula]
        registros = self.gestor.obtener_registros_estudiante(cedula)

        # Limpiar texto previo
        self.text_resumen.delete("1.0", tk.END)

        encabezado = f"Resumen de notas para: {estudiante.nombre} (Cédula: {estudiante.cedula})\n\n"
        self.text_resumen.insert(tk.END, encabezado)

        if not registros:
            self.text_resumen.insert(tk.END, "No tiene cursos matriculados.\n")
            return

        for registro in registros:
            estado = "Aprobado" if registro.esta_aprobado() else "Reprobado"
            nota_str = "Sin nota" if registro.nota is None else f"{registro.nota}"
            linea = f"- {registro.curso.codigo} {registro.curso.nombre}: {nota_str} ({estado})\n"
            self.text_resumen.insert(tk.END, linea)

