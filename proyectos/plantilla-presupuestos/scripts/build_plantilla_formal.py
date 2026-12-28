"""Opción formal de la plantilla de presupuesto: cada dato en su recuadro, como una factura o un formulario oficial.

Mismo esquema y mismas fórmulas del formato original de Legacy.
Uso: python3 build_plantilla_formal.py <logo> <salida.xlsx>
"""
import sys, datetime as dt
import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.drawing.image import Image as XLImage

LOGO, OUT = sys.argv[1], sys.argv[2]
FN, BLACK, TINT = "Arial", "000000", "FDF1D6"
def F(size=10): return Font(name=FN, size=size, color=BLACK)
SD = Side(style="thin", color=BLACK)
GRID = Border(left=SD, right=SD, top=SD, bottom=SD)
def A(h="left", v="center", wrap=False, indent=1): return Alignment(horizontal=h, vertical=v, wrap_text=wrap, indent=indent)
def fill(c): return PatternFill("solid", start_color=c, end_color=c)
MONEY = '"$"#,##0'

items = [
    (2, "Vuelos Bog - Cali - Bog (equipo BetPlay)", 6, 1, 1990000, 1500000, 0.75),
    (5, "Hotel - habitaciones Sencillas una noche", 6, 1, 560000, 325000, 0.75),
    (7, "Alimentación e hidratación (Grupo Cali). Incluye almuerzo y estadio. Experiencia VIP", 20, 1, 300000, 230000, 0.7),
    (8, "Transportes Grupo completo en Cali", 1, 1, 2100000, "=437500*3", 0.7),
    (9, "Equipo Logístico y atención", 1, 1, 4500000, 3200000, 0.7),
]

wb = openpyxl.Workbook()
ws = wb.active; ws.title = "Presupuesto"; ws.sheet_view.showGridLines = False
for k, w in {"A": 8, "B": 14, "C": 11, "D": 11, "E": 11, "F": 8, "G": 8, "H": 17, "I": 21,
             "J": 4, "K": 17, "L": 17, "M": 19}.items():
    ws.column_dimensions[k].width = w

def cell(ref, val, size=10, al=None, fmt=None, tint=False):
    c = ws[ref]; c.value = val; c.font = F(size); c.alignment = al or A()
    if fmt: c.number_format = fmt
    if tint: c.fill = fill(TINT)
    return c

def frame(rng, tint=False):
    """Recuadro en todas las celdas de un rango (también las combinadas)."""
    for row in ws[rng if ":" in rng else f"{rng}:{rng}"]:
        for c in row:
            c.border = GRID
            if tint: c.fill = fill(TINT)

def field(rng, val, size=10, al=None, fmt=None, tint=False):
    ws.merge_cells(rng) if ":" in rng else None
    first = rng.split(":")[0]
    cell(first, val, size, al, fmt, tint); frame(rng, tint)

# 1 a 2. Logo
img = XLImage(LOGO); img.width, img.height = 84, 66; ws.add_image(img, "A1")
ws.row_dimensions[1].height = 26; ws.row_dimensions[2].height = 26
# 3 a 5. Título y datos de la cotización
ws.merge_cells("A3:G5"); cell("A3", "Presupuesto", 18, A("left", "bottom", indent=0))
for i, (lab, val, fmt) in enumerate([("No.", 1, "0"), ("Cotización", "C602", "@"), ("Fecha", dt.date(2026, 12, 22), "dd/mm/yyyy")]):
    r = 3 + i
    field(f"H{r}", lab, 9, tint=True); field(f"I{r}", val, 10, A("right"), fmt)
    ws.row_dimensions[r].height = 19
# 6. Legacy
ws.row_dimensions[6].height = 20
field("A6:D6", "Legacy Sports Consulting SAS", 9); field("E6:G6", "NIT 901004650-4", 9, A("center", indent=0))
field("H6:I6", "Contacto 322 284 1532", 9, A("right"))
# 7. Cliente
ws.row_dimensions[7].height = 28
field("A7:I7", "BETPLAY", 13)
ws.row_dimensions[8].height = 8
# 9 a 12. Proyecto
for i, (lab, val) in enumerate([("Producto", "EXP. PARTIDO COL VS CHILE"), ("Fecha", "NOVIEMBRE 2026"),
                                ("Ciudad", "CALI"), ("Gerente de proyecto", "Pedro Aguirre")]):
    r = 9 + i
    field(f"A{r}:D{r}", lab, 9, tint=True); field(f"E{r}:I{r}", val, 10)
    ws.row_dimensions[r].height = 19
# 13. Encabezado
HR = 13
for rng, t, al in [("A13", "Ítem", "center"), ("B13:E13", "Descripción", "left"), ("F13", "Cant.", "center"),
                   ("G13", "Días", "center"), ("H13", "Valor unitario", "right"), ("I13", "Total", "right"),
                   ("K13", "Precio sugerido", "right"), ("L13", "Costo unitario", "right"), ("M13", "Costo total", "right")]:
    field(rng, t, 9, A(al, indent=0 if al == "center" else 1), tint=True)
ws.row_dimensions[HR].height = 24
# 14. Franja del producto
ws.row_dimensions[14].height = 21
field("A14:I14", "=E9", 9.5)
# Ítems
FI = 15
for k, (n, d, q, dd, vu, cu, fac) in enumerate(items):
    r = FI + k
    field(f"A{r}", n, 9.5, A("center", indent=0)); field(f"B{r}:E{r}", d, 9.5, A("left", wrap=True))
    field(f"F{r}", q, 9.5, A("center", indent=0)); field(f"G{r}", dd, 9.5, A("center", indent=0))
    field(f"H{r}", vu, 9.5, A("right"), MONEY); field(f"I{r}", f"=H{r}*F{r}*G{r}", 9.5, A("right"), MONEY)
    field(f"K{r}", f"=L{r}/{fac}", 9.5, A("right"), MONEY); field(f"L{r}", cu, 9.5, A("right"), MONEY)
    field(f"M{r}", f"=L{r}*F{r}*G{r}", 9.5, A("right"), MONEY)
    ws.row_dimensions[r].height = 30
LI = FI + len(items) - 1
# Totales, justo debajo
T = LI + 1
tot = [("Subtotal", f"=SUM(I{FI}:I{LI})"), ("Comisión agencia", f"=I{T}*0.1"), ("Total antes de impuestos", f"=SUM(I{T}:I{T+1})"),
       ("IVA", f"=I{T+2}*0.19"), ("Total", f"=I{T+2}+I{T+3}")]
for i, (lab, f) in enumerate(tot):
    r = T + i; big = i == 4
    field(f"F{r}:H{r}", lab, 11 if big else 9.5, A("right"), tint=True)
    field(f"I{r}", f, 12 if big else 10, A("right"), MONEY, tint=big)
    ws.row_dimensions[r].height = 28 if big else 20
for r, lab, f, fmt in [(T, "Costos", f"=SUM(M{FI}:M{LI})", MONEY), (T + 1, "Utilidad", f"=I{T+2}-M{T}", MONEY),
                       (T + 3, "Margen", f"=M{T+1}/I{T+2}", "0%")]:
    field(f"K{r}:L{r}", lab, 9.5, A("right"), tint=True); field(f"M{r}", f, 10, A("right"), fmt)
# Observaciones
field(f"A{T}:D{T}", "Observaciones", 9, tint=True)
field(f"A{T+1}:D{T+4}", None, 9, A("left", "top", True))
# Impresión
last = T + 5
ws.row_dimensions[last].height = 10
ws.print_area = f"A1:I{last}"
ws.page_setup.paperSize = ws.PAPERSIZE_LETTER; ws.page_setup.orientation = "portrait"
ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
ws.print_options.horizontalCentered = True
ws.page_margins.left = ws.page_margins.right = 0.6; ws.page_margins.top = 0.6; ws.page_margins.bottom = 0.6
ws.freeze_panes = "A15"
wb.save(OUT)
print("ok", OUT)
