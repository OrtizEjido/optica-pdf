import tkinter as tk
from tkinter import ttk
from tkcalendar import DateEntry
from datetime import date


class SectionGeneral(ttk.LabelFrame):

    def __init__(self, parent, vars_dict):
        super().__init__(parent, text="Datos Generales", padding=10)

        self.vars = vars_dict

        # Variables
        self.vars["nombre"] = tk.StringVar()
        self.vars["folio"] = tk.StringVar()
        self.vars["fecha"] = tk.StringVar(value=date.today().strftime("%Y-%m-%d"))

        # Nombre
        ttk.Label(self, text="Nombre:").grid(row=0, column=0, sticky="w")
        ttk.Entry(self, textvariable=self.vars["nombre"], width=40)\
            .grid(row=0, column=1, padx=6, sticky="w")

        # Folio
        ttk.Label(self, text="Folio:").grid(row=0, column=2, sticky="w")
        ttk.Entry(self, textvariable=self.vars["folio"], width=12)\
            .grid(row=0, column=3, padx=6, sticky="w")

        # Fecha con DateEntry
        ttk.Label(self, text="Fecha:").grid(row=0, column=4, sticky="w")

        self.date_picker = DateEntry(
            self,
            width=12,
            date_pattern="yyyy-mm-dd"
        )
        self.date_picker.grid(row=0, column=5, padx=6, sticky="w")

        # Actualiza variable cuando cambia fecha
        self.date_picker.bind("<<DateEntrySelected>>", self._update_fecha)

    def _update_fecha(self, event=None):
        self.vars["fecha"].set(
            self.date_picker.get_date().strftime("%Y-%m-%d")
        )