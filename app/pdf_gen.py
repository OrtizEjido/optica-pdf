from reportlab.pdfgen import canvas
from reportlab.lib.colors import black
from reportlab.pdfbase.pdfmetrics import stringWidth

from app.constants import PAGE_SIZE, DEFAULT_FOLIO
from app.utils import safe_filename


def build_pdf_filename(folio: str, nombre: str) -> str:
    folio_clean = (folio or DEFAULT_FOLIO).strip() or DEFAULT_FOLIO
    nombre_clean = safe_filename(nombre)
    return f"{folio_clean}_{nombre_clean}.pdf"


def _center_text(c: canvas.Canvas, x_center: float, y: float, text: str, font="Helvetica", size=8):
    c.setFont(font, size)
    w = stringWidth(text, font, size)
    c.drawString(x_center - w / 2, y, text)


def _draw_checkbox(c: canvas.Canvas, x: float, y: float, size: float = 8, checked: bool = False):
    # (x,y) es esquina inferior izquierda del cuadrito
    c.setFont("Helvetica", size)
    c.rect(x, y, size, size, stroke=1, fill=0)
    if checked:
        c.setFont("Helvetica-Bold", size)
        c.drawString(x + 1.4, y + 0.5, "X")


def _draw_line(c: canvas.Canvas, x1: float, y1: float, x2: float, y2: float, width: float = 1):
    c.setLineWidth(width)
    c.line(x1, y1, x2, y2)


def _draw_rect(c: canvas.Canvas, x: float, y: float, w: float, h: float, width: float = 1):
    c.setLineWidth(width)
    c.rect(x, y, w, h, stroke=1, fill=0)


def generar_pdf(datos: dict) -> str:
    """
    Replica el formato a puro dibujo (sin plantilla).
    OJO: coordenadas iniciales aproximadas. Las iremos calibrando.
    """
    filename = build_pdf_filename(datos.get("folio"), datos.get("nombre"))

    c = canvas.Canvas(filename, pagesize=PAGE_SIZE)
    W, H = PAGE_SIZE
    c.setStrokeColor(black)
    c.setFillColor(black)

    # -------------------------
    # Header
    # -------------------------
    # Logo simple (texto)
    # c.setFont("Helvetica-Bold", 10)
    # c.drawString(10, H - 14, "OPTICA")
    # c.setFont("Helvetica-Bold", 10)
    # c.drawString(43, H - 14, "popular")

    # Dirección centrada
    c.setFont("Helvetica", 8)
    _center_text(c, W / 2, H - 18, "De Los Presidentes #828", size=8)
    _center_text(c, W / 2, H - 28, "Río Nuevo, Mexicali B.C.", size=8)
    _center_text(c, W / 2, H - 38, "(686) 290-6724", size=8)

    # No. folio (derecha)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(W - 70, H - 24, f"Nº {datos.get('folio','')}".strip())

    # Nombre / Fecha líneas
    c.setFont("Helvetica", 9)
    c.drawString(20, H - 52, "Nombre:")
    _draw_line(c, 54, H - 54, W - 20, H - 54, 1)

    c.drawString(W - 85, H - 36, "Fecha:")
    _draw_line(c, W - 57, H - 38, W - 18, H - 38, 1)

    # Texto capturado
    c.setFont("Helvetica", 8)
    c.drawString(58, H - 51.5, datos.get("nombre", "")[:50])
    c.drawString(W - 56, H - 35.5, datos.get("fecha", "")[:12])

    # -------------------------
    # Tabla graduación
    # -------------------------
    # Caja grande
    table_x = 30
    table_y = H - 100
    table_w = W - (table_x + 30)
    table_h = 34
    _draw_rect(c, table_x, table_y, table_w, table_h, 1)

    # Columnas: ESF, CIL, EJE, ADD, PRISMA, BASE
    cols = ["ESF", "CIL", "EJE", "ADD", "PRISMA", "BASE"]
    # proporciones (ajustables)
    col_ws = [table_w * 0.16, table_w * 0.16, table_w * 0.16, table_w * 0.16, table_w * 0.18, table_w * 0.18]

    # Línea horizontal (separa encabezado)
    header_h = table_h * 0.33
    _draw_line(c, table_x, table_y + table_h - header_h, table_x + table_w, table_y + table_h - header_h, 1)

    # Línea horizontal (separa OD/OS)
    mid_y = table_y + (table_h - header_h) / 2
    _draw_line(c, table_x, mid_y, table_x + table_w, mid_y, 1)

    # Líneas verticales
    x = table_x
    for w in col_ws[:-1]:
        x += w
        _draw_line(c, x, table_y, x, table_y + table_h, 1)

    # Encabezados centrados
    c.setFont("Helvetica-Bold", 8)
    x = table_x
    for i, col in enumerate(cols):
        _center_text(c, x + col_ws[i] / 2, table_y + table_h - header_h + 4, col, size=8)
        x += col_ws[i]

    # OD / OS etiquetas (izquierda de la tabla)
    c.setFont("Helvetica", 8)
    c.drawString(12, mid_y + 4, "OD")
    c.drawString(12, table_y + 4, "OS")

    # Valores en tabla
    c.setFont("Helvetica", 8)
    # fila OD (parte superior del cuerpo)
    od_y = mid_y + 4
    os_y = table_y + 4

    od_vals = [datos.get("od_esf",""), datos.get("od_cil",""), datos.get("od_eje",""), datos.get("od_add",""), datos.get("od_prisma",""), datos.get("od_base","")]
    os_vals = [datos.get("os_esf",""), datos.get("os_cil",""), datos.get("os_eje",""), datos.get("os_add",""), datos.get("os_prisma",""), datos.get("os_base","")]

    x = table_x + 4
    for i, w in enumerate(col_ws):
        c.drawString(x, od_y, str(od_vals[i])[:10])
        x += w

    x = table_x + 4
    for i, w in enumerate(col_ws):
        c.drawString(x, os_y, str(os_vals[i])[:10])
        x += w

    # -------------------------
    # Sección MATERIAL + opciones
    # -------------------------
    c.setFont("Helvetica-Bold", 9)
    _center_text(c, W / 2, H - 115, "MATERIAL", size=9)

    # Coordenadas base para “listas”
    left_x = 20
    mid_x = W / 2 - 40
    right_x = W - 100
    start_y = H - 130
    row_gap = 14
    box = 7

    # Fila superior materiales
    c.setFont("Helvetica", 8)
    mats = ["CR39", "Policarbonato", "Trivex", "Alta definición", "Hi index"]
    mx = [left_x, left_x + 44, left_x + 108, left_x + 150, left_x + 220]
    for label, x0 in zip(mats, mx):
        _draw_checkbox(c, x0, start_y, size=box, checked=bool(datos.get(f"mat_{label}", False)))
        c.drawString(x0 + box + 3, start_y + 1, label)

    # Columnas de opciones (izq / centro / der) como el formato
    # Izquierda (tipo lente)
    y = start_y - 20
    left_items = ["Monofocal", "Bifocal 28mm", "Bifocal 35mm", "Progresivo", "Prog. corredor corto", "Younger"]
    tipo_seleccionado = datos.get("tipo_lente", "")

    for i, label in enumerate(left_items):
        yy = y - i * row_gap
        checked = (tipo_seleccionado == label)
        _draw_checkbox(c, left_x, yy, size=box, checked=checked)
        c.drawString(left_x + box + 3, yy + 1, label)

    # Centro (tratamientos)
    center_items = ["Blanco", "AR", "Fotocromático", "Crizal", "Polarizado", "Espejeado"]
    for i, label in enumerate(center_items):
        yy = y - i * row_gap
        _draw_checkbox(c, mid_x, yy, size=box, checked=bool(datos.get(f"trat_{label}", False)))
        c.drawString(mid_x + box + 3, yy + 1, label)

    # Derecha (hi index + otros)
    right_items = ["Bi cóncavo", "Hi index 1.56", "Hi index 1.67", "Hi index 1.72", "Bifocal 45mm"]
    for i, label in enumerate(right_items):
        yy = y - i * row_gap
        # algunos son material, otros tipo (bifocal 45mm) — lo marcamos según corresponda
        if label.startswith(("Bi", "Hi")):
            checked = bool(datos.get(f"mat_{label}", False))
        else:
            checked = (datos.get("tipo_lente", "") == label)

        _draw_checkbox(c, right_x, yy, size=box, checked=checked)
        c.drawString(right_x + box + 3, yy + 1, label)

    # "Otro ________"
    otro_y = y - len(right_items) * row_gap - (20)
    _draw_checkbox(c, left_x, otro_y, size=box, checked=bool((datos.get("trat_otro_texto") or "").strip()))
    c.drawString(left_x + box + 3, otro_y + 1, "Otro")
    _draw_line(c, left_x + box + 28, otro_y + 2, W - 20, otro_y + 2, 1)
    c.drawString(left_x + box + 30, otro_y + 4, (datos.get("trat_otro_texto") or "")[:22])

    # -------------------------
    # DIP / A.O. + Tinte
    # -------------------------
    # zona inferior
    dip_y = H - 260  # ajustable
    c.setFont("Helvetica", 8)
    c.drawString(20, dip_y, "DIP")
    _draw_line(c, 33, dip_y - 2, 70, dip_y - 2, 1)
    c.drawString(30, dip_y, (datos.get("dip") or "")[:8])

    c.drawString(78, dip_y, "A.O.")
    _draw_line(c, 98, dip_y - 2, 140, dip_y - 2, 1)
    c.drawString(101, dip_y, (datos.get("ao") or "")[:8])

    c.drawString(150, dip_y, "Tinte.")
    # Intensidades 1-4 + Gradiente
    # cuadritos
    t_x = 175
    for n in ["1", "2", "3", "4"]:
        _draw_checkbox(c, t_x, dip_y - 6, size=box, checked=(str(datos.get("tinte_int","")) == n))
        c.drawString(t_x + box + 2, dip_y - 4, n)
        t_x += 20

    _draw_checkbox(c, t_x, dip_y - 6, size=box, checked=bool(datos.get("tinte_grad", False)))
    c.drawString(t_x + box + 3, dip_y - 4, "Gradiente")

    # Colores de tinte
    color_y = dip_y - 16
    colors = ["Sahara", "Gris", "Rosa", "Verde", "Ámbar", "Amarillo"]
    x0 = 20
    for col in colors:
        _draw_checkbox(c, x0, color_y - 6, size=box, checked=(datos.get("tinte_color") == col))
        c.drawString(x0 + box + 3, color_y - 4, col)
        x0 += 43 if col != "Amarillo" else 55

    # -------------------------
    # ARMAZON
    # -------------------------
    c.setFont("Helvetica-Bold", 9)
    _center_text(c, W / 2, dip_y - 40 , "ARMAZON", size=9)

    arm_y = dip_y - 60  # ajustable
    c.setFont("Helvetica", 8)
    arm_items = ["Óptica", "Paciente", "Metal", "Acetato", "Ranurado", "3 piezas"]
    ax = 20
    for a in arm_items:
        _draw_checkbox(c, ax, arm_y, size=box, checked=bool(datos.get(f"arm_{a}", False)))
        c.drawString(ax + box + 3, arm_y + 1, a)
        ax += 40 if a not in ("3 piezas", "Ranurado", "Paciente") else 54

    # Fecha prometida / Observaciones
    base_y = arm_y - 20  # ajustable
    c.drawString(20, base_y, "Fecha prometida:")
    _draw_line(c, 81, base_y - 2, 140, base_y - 2, 1)
    c.drawString(83, base_y, (datos.get("fecha_prometida") or "")[:12])

    c.drawString(150, base_y, "Observaciones:")
    _draw_line(c, 214, base_y - 2, W - 20, base_y - 2, 1)
    c.drawString(216, base_y, (datos.get("observaciones") or "")[:40])

    c.save()
    return filename