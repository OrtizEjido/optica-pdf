import tkinter as tk
from tkinter import ttk


class SectionOpciones(ttk.LabelFrame):

    def __init__(self, parent, vars_dict):
        super().__init__(parent, text="Material y Opciones", padding=10)

        self.vars = vars_dict

        # =========================
        # MATERIAL
        # =========================
        mat_frame = ttk.LabelFrame(self, text="Material", padding=8)
        mat_frame.grid(row=0, column=0, padx=8, sticky="n")

        materiales = [
            "CR39",
            "Policarbonato",
            "Trivex",
            "Alta definición",
            "Hi index",
            "Hi index 1.56",
            "Hi index 1.67",
            "Hi index 1.72",
            "Bi cóncavo"
        ]

        for i, mat in enumerate(materiales):
            var = tk.BooleanVar()
            self.vars[f"mat_{mat}"] = var
            ttk.Checkbutton(mat_frame, text=mat, variable=var)\
                .grid(row=i, column=0, sticky="w")

        # =========================
        # TIPO LENTE (RADIO)
        # =========================
        tipo_frame = ttk.LabelFrame(self, text="Tipo de Lente", padding=8)
        tipo_frame.grid(row=0, column=1, padx=8, sticky="n")

        tipo_var = tk.StringVar(value="Monofocal")
        self.vars["tipo_lente"] = tipo_var

        tipos = [
            "Monofocal",
            "Bifocal 28mm",
            "Bifocal 35mm",
            "Bifocal 45mm",
            "Progresivo",
            "Prog. corredor corto",
            "Younger"
        ]

        for i, tipo in enumerate(tipos):
            ttk.Radiobutton(
                tipo_frame,
                text=tipo,
                variable=tipo_var,
                value=tipo
            ).grid(row=i, column=0, sticky="w")

        # =========================
        # TRATAMIENTOS
        # =========================
        trat_frame = ttk.LabelFrame(self, text="Tratamientos", padding=8)
        trat_frame.grid(row=0, column=2, padx=8, sticky="n")

        tratamientos = [
            "Blanco",
            "AR",
            "Fotocromático",
            "Crizal",
            "Polarizado",
            "Espejeado"
        ]

        for i, t in enumerate(tratamientos):
            var = tk.BooleanVar()
            self.vars[f"trat_{t}"] = var
            ttk.Checkbutton(trat_frame, text=t, variable=var)\
                .grid(row=i, column=0, sticky="w")

        # Otro tratamiento
        self.vars["trat_otro_texto"] = tk.StringVar()
        ttk.Label(trat_frame, text="Otro:").grid(row=len(tratamientos), column=0, sticky="w")
        ttk.Entry(trat_frame, textvariable=self.vars["trat_otro_texto"], width=20)\
            .grid(row=len(tratamientos)+1, column=0, sticky="w")