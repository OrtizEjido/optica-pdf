import re

# -------------------------
# DECIMALES
# -------------------------

def is_valid_decimal_partial(s: str) -> bool:
    """
    Permite escritura parcial:
    '', '+', '-', '.', '+.', '-.', '1', '1.', '1.2', '-0.75', '+.5', etc.
    """
    if s == "":
        return True
    s = s.replace(",", ".")
    return re.fullmatch(r"[+-]?(\d+(\.\d*)?|\.\d*)?", s) is not None


def format_signed_decimal(s: str) -> str:
    """
    Devuelve decimal formateado con 2 decimales y signo.
    Si es inválido o solo quedó '+', '-', '.', '+.', '-.' => devuelve ''.
    """
    s = (s or "").strip()
    if s == "":
        return ""

    s = s.replace(",", ".")

    if s in {"+", "-", ".", "+.", "-."}:
        return ""

    try:
        val = float(s)
    except ValueError:
        return ""

    # RANGO (como pediste): -16.00 a +20.00
    if val < -16.00 or val > 20.00:
        return ""

    # Evita -0.00
    if abs(val) < 0.0005:
        val = 0.0

    return f"{val:+.2f}"


# -------------------------
# EJE
# -------------------------

def is_valid_eje_partial(s: str) -> bool:
    if s == "":
        return True
    return s.isdigit() and len(s) <= 3


def format_eje(s: str) -> str:
    """
    Devuelve entero 0..180 como string o '' si inválido.
    """
    s = (s or "").strip()
    if s == "":
        return ""

    if not s.isdigit():
        return ""

    val = int(s)
    if val < 0 or val > 180:
        return ""

    return str(val)