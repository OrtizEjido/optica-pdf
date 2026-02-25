import tkinter as tk
from tkinter import ttk
from tkcalendar import DateEntry
from datetime import date


class SectionTinteEntrega(ttk.LabelFrame):

    def __init__(self, parent, vars_dict):
        super().__init__(parent, text="Tinte / Armazón / Entrega", padding=10)

        self.vars = vars_dict

        # =========================
        # DIP y A.O.
        # =========================
        self.vars["dip"] = tk.StringVar()
        self.vars["ao"] = tk.StringVar()

        ttk.Label(self, text="DIP:").grid(row=0, column=0, sticky="w")
        ttk.Entry(self, textvariable=self.vars["dip"], width=8)\
            .grid(row=0, column=1, padx=6)

        ttk.Label(self, text="A.O.:").grid(row=0, column=2, sticky="w")
        ttk.Entry(self, textvariable=self.vars["ao"], width=8)\
            .grid(row=0, column=3, padx=6)

        # =========================
        # TINTE
        # =========================
        self.vars["tinte_int"] = tk.StringVar(value="1")
        self.vars["tinte_grad"] = tk.BooleanVar()
        self.vars["tinte_color"] = tk.StringVar(value="Gris")

        ttk.Label(self, text="Intensidad:").grid(row=1, column=0, sticky="w")
        ttk.Combobox(
            self,
            textvariable=self.vars["tinte_int"],
            values=["1", "2", "3", "4"],
            width=5,
            state="readonly"
        ).grid(row=1, column=1, padx=6)

        ttk.Checkbutton(self, text="Gradiente", variable=self.vars["tinte_grad"])\
            .grid(row=1, column=2)

        ttk.Label(self, text="Color:").grid(row=1, column=3, sticky="w")
        ttk.Combobox(
            self,
            textvariable=self.vars["tinte_color"],
            values=["Sahara", "Gris", "Rosa", "Verde", "Ámbar", "Amarillo"],
            width=12,
            state="readonly"
        ).grid(row=1, column=4, padx=6)

        # =========================
        # ARMAZÓN
        # =========================
        armazones = ["Óptica", "Paciente", "Metal", "Acetato", "Ranurado", "3 piezas"]

        for i, arm in enumerate(armazones):
            var = tk.BooleanVar()
            self.vars[f"arm_{arm}"] = var
            ttk.Checkbutton(self, text=arm, variable=var)\
                .grid(row=2, column=i, sticky="w")

        # =========================
        # ENTREGA
        # =========================
        self.vars["fecha_prometida"] = tk.StringVar(value=date.today().strftime("%Y-%m-%d"))
        self.vars["observaciones"] = tk.StringVar()

        ttk.Label(self, text="Fecha prometida:").grid(row=3, column=0, sticky="w")
        self.date_prom = DateEntry(
            self,
            width=12,
            date_pattern="yyyy-mm-dd"
        )
        self.date_prom.grid(row=3, column=1, padx=6)
        self.date_prom.bind("<<DateEntrySelected>>", self._update_fecha)

        ttk.Label(self, text="Observaciones:").grid(row=4, column=0, sticky="w")
        ttk.Entry(self, textvariable=self.vars["observaciones"], width=60)\
            .grid(row=4, column=1, columnspan=4, sticky="w", pady=4)

    def _update_fecha(self, event=None):
        self.vars["fecha_prometida"].set(
            self.date_prom.get_date().strftime("%Y-%m-%d")
        )