import tkinter as tk
from tkinter import ttk, messagebox

from app.validators import (
    is_valid_decimal_partial,
    format_signed_decimal,
    is_valid_eje_partial,
    format_eje
)


class SectionGraduacion(ttk.LabelFrame):

    def __init__(self, parent, vars_dict):
        super().__init__(parent, text="Graduación", padding=10)

        self.vars = vars_dict

        vcmd_decimal = (self.register(is_valid_decimal_partial), "%P")
        vcmd_eje = (self.register(is_valid_eje_partial), "%P")

        headers = ["", "ESF", "CIL", "EJE", "ADD", "PRISMA", "BASE"]
        for col, text in enumerate(headers):
            ttk.Label(self, text=text).grid(row=0, column=col)

        self._create_row("od", 1, vcmd_decimal, vcmd_eje)
        self._create_row("os", 2, vcmd_decimal, vcmd_eje)

    def _on_decimal_focus_out(self, var: tk.StringVar, entry: ttk.Entry):
        raw = (var.get() or "").strip()
        if raw == "":
            return

        formatted = format_signed_decimal(raw)

        # Si el usuario dejó solo + o -, lo limpiamos sin error
        if raw in {"+", "-", ".", "+.", "-."}:
            var.set("")
            return

        if formatted == "":
            messagebox.showerror(
                "Valor inválido",
                "Ingresa un valor decimal entre -16.00 y +20.00."
            )
            var.set("")
            entry.focus_set()
            return

        var.set(formatted)

    def _on_eje_focus_out(self, var: tk.StringVar, entry: ttk.Entry):
        raw = (var.get() or "").strip()
        if raw == "":
            return

        formatted = format_eje(raw)
        if formatted == "":
            messagebox.showerror(
                "EJE inválido",
                "EJE debe ser un número entero entre 0 y 180."
            )
            var.set("")
            entry.focus_set()
            return

        var.set(formatted)

    def _create_row(self, prefix, row, vcmd_decimal, vcmd_eje):
        ttk.Label(self, text=prefix.upper()).grid(row=row, column=0)

        for i, field in enumerate(["esf", "cil", "eje", "add", "prisma", "base"]):
            var = tk.StringVar()
            self.vars[f"{prefix}_{field}"] = var

            if field == "eje":
                entry = ttk.Entry(self, textvariable=var, validate="key", validatecommand=vcmd_eje)
                entry.bind("<FocusOut>", lambda e, v=var, en=entry: self._on_eje_focus_out(v, en))
            else:
                entry = ttk.Entry(self, textvariable=var, validate="key", validatecommand=vcmd_decimal)
                entry.bind("<FocusOut>", lambda e, v=var, en=entry: self._on_decimal_focus_out(v, en))

            entry.grid(row=row, column=i + 1, padx=4)