import tkinter as tk
from tkinter import ttk, messagebox

from app.pdf_gen import generar_pdf
from .section_general import SectionGeneral
from .section_graduacion import SectionGraduacion
from .section_opciones import SectionOpciones
from .section_tinte_entrega import SectionTinteEntrega


class App(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("Óptica - Orden de Lentes")
        self.geometry("1000x750")

        self.vars = {}

        container = ttk.Frame(self, padding=12)
        container.pack(fill="both", expand=True)

        self.section_general = SectionGeneral(container, self.vars)
        self.section_graduacion = SectionGraduacion(container, self.vars)
        self.section_opciones = SectionOpciones(container, self.vars)
        self.section_tinte = SectionTinteEntrega(container, self.vars)

        self.section_general.pack(fill="x", pady=6)
        self.section_graduacion.pack(fill="x", pady=6)
        self.section_opciones.pack(fill="both", expand=True, pady=6)
        self.section_tinte.pack(fill="x", pady=6)

        actions = ttk.Frame(container)
        actions.pack(fill="x", pady=10)

        ttk.Button(actions, text="Generar PDF", command=self.on_generar).pack(side="left", padx=6)
        ttk.Button(actions, text="Limpiar", command=self.on_limpiar).pack(side="left", padx=6)

    def get_data(self):
        return {k: v.get() for k, v in self.vars.items()}

    def on_generar(self):
        filename = generar_pdf(self.get_data())
        messagebox.showinfo("PDF generado", filename)

    def on_limpiar(self):
        for var in self.vars.values():
            var.set("")