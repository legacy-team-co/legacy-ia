"""Opción D de la plantilla de presupuesto: la más trabajada en diseño.

Mismo esquema y mismas fórmulas del formato original de Legacy. Una línea amarilla vertical recorre el documento
por la izquierda, el título y el cliente van grandes y el total cierra en amarillo.
Usa Century Gothic, que viene con Office en Windows y Mac, para que se vea igual en cualquier computador.
Uso: python3 build_plantilla_diseno.py <logo> <salida.xlsx>
"""
import sys, datetime as dt
import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.drawing.image import Image as XLImage

LOGO, OUT = sys.argv[1], sys.argv[2]
FN, BLACK, Y, HAIR = "Century Gothic", "000000", "F9AE00", "E6E0D3"
def F(size=10, color=BLACK): return Font(name=FN, size=size, color=color)
def S(c=HAIR, s="thin"): return Side(style=s, color=c)
def A(h="left", v="center", wrap=False, indent=0): return Alignment(horizontal=h, vertical=v, wrap_text=wrap, indent=indent)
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
for k, w in {"A": 9, "B": 14, "C": 11, "D": 11, "E": 11, "F": 8, "G": 8, "H": 17, "I": 21,
             "J": 4, "K": 17, "L": 17, "M": 19}.items():
    ws.column_dimensions[k].width = w

def put(ref, val, size=10, color=BLACK, al=None, fmt=None):
    c = ws[ref]; c.value = val; c.font = F(size, color); c.alignment = al or A()
    if fmt: c.number_format = fmt
    return c

def under(row, cols="ABCDEFGHI", color=HAIR, style="thin"):
    for col in cols:
        b = ws[f"{col}{row}"].border
        ws[f"{col}{row}"].border = Border(left=b.left, right=b.right, top=b.top, bottom=S(color, style))

# 1 a 2. Logo
img = XLImage(LOGO); img.width, img.height = 80, 63; ws.add_image(img, "B1")
ws.row_dimensions[1].height = 26; ws.row_dimensions[2].height = 26
# 3 a 5. Título y datos de la cotización
ws.merge_cells("B3:G3"); put("B3", "Propuesta económica", 9, BLACK, A("left", "bottom"))
ws.merge_cells("B4:G5"); put("B4", "Presupuesto", 26, BLACK, A("left", "center"))
for i, (lab, val, fmt) in enumerate([("No.", 1, "0"), ("Cotización", "C602", "@"), ("Fecha", dt.date(2026, 12, 22), "dd/mm/yyyy")]):
    r = 3 + i
    put(f"H{r}", lab, 9, BLACK, A("right")); put(f"I{r}", val, 10, BLACK, A("right"), fmt)
    ws.row_dimensions[r].height = 22
# 6. Legacy
ws.row_dimensions[6].height = 24
ws.merge_cells("B6:D6"); put("B6", "Legacy Sports Consulting SAS", 8, BLACK, A("left", "bottom"))
ws.merge_cells("E6:G6"); put("E6", "NIT 901004650-4", 8, BLACK, A("center", "bottom"))
ws.merge_cells("H6:I6"); put("H6", "Contacto 322 284 1532", 8, BLACK, A("right", "bottom"))
under(6, "BCDEFGHI", Y, "medium")
# 7. Cliente
ws.row_dimensions[7].height = 44
ws.merge_cells("B7:I7"); put("B7", "BETPLAY", 18, BLACK, A("left", "bottom"))
ws.row_dimensions[8].height = 10
# 9 a 12. Proyecto
for i, (lab, val) in enumerate([("Producto", "EXP. PARTIDO COL VS CHILE"), ("Fecha", "NOVIEMBRE 2026"),
                                ("Ciudad", "CALI"), ("Gerente de proyecto", "Pedro Aguirre")]):
    r = 9 + i
    ws.merge_cells(f"B{r}:D{r}"); put(f"B{r}", lab, 8.5)
    ws.merge_cells(f"E{r}:I{r}"); put(f"E{r}", val, 10)
    ws.row_dimensions[r].height = 19
ws.row_dimensions[12].height = 19
# 13. Encabezado de la tabla
HR = 13
ws.row_dimensions[HR].height = 36
ws.merge_cells(f"B{HR}:E{HR}")
for col, t, al in [("A", "Ítem", "center"), ("B", "Descripción", "left"), ("F", "Cant.", "center"), ("G", "Días", "center"),
                   ("H", "Valor unitario", "right"), ("I", "Total", "right"),
                   ("K", "Precio sugerido", "right"), ("L", "Costo unitario", "right"), ("M", "Costo total", "right")]:
    put(f"{col}{HR}", t, 8.5, BLACK, A(al, "bottom"))
under(HR, "ABCDEFGHI", BLACK); under(HR, "KLM", BLACK)
# 14. Franja del producto, como texto de sección en amarillo
ws.row_dimensions[HR + 1].height = 26
ws.merge_cells(f"B{HR+1}:I{HR+1}"); put(f"B{HR+1}", "=E9", 9, "C98500", A("left", "center"))
# Ítems
FI = HR + 2
for k, (n, d, q, dd, vu, cu, fac) in enumerate(items):
    r = FI + k
    ws.merge_cells(f"B{r}:E{r}")
    for col, v in zip("ABFGH", (n, d, q, dd, vu)): ws[f"{col}{r}"] = v
    ws[f"I{r}"] = f"=H{r}*F{r}*G{r}"
    ws[f"L{r}"] = cu; ws[f"K{r}"] = f"=L{r}/{fac}"; ws[f"M{r}"] = f"=L{r}*F{r}*G{r}"
    for col in "ABCDEFGHIKLM":
        c = ws[f"{col}{r}"]; c.font = F(9.5)
        c.alignment = A({"A": "center", "B": "left", "F": "center", "G": "center"}.get(col, "right"), "center", col == "B")
        if col in "HIKLM": c.number_format = MONEY
    under(r, "ABCDEFGHI"); under(r, "KLM")
    ws.row_dimensions[r].height = 32
LI = FI + len(items) - 1
# Totales
T = LI + 1
tot = [("Subtotal", f"=SUM(I{FI}:I{LI})"), ("Comisión agencia", f"=I{T}*0.1"), ("Total antes de impuestos", f"=SUM(I{T}:I{T+1})"),
       ("IVA", f"=I{T+2}*0.19"), ("Total", f"=I{T+2}+I{T+3}")]
for i, (lab, f) in enumerate(tot):
    r = T + i
    ws.merge_cells(f"F{r}:H{r}"); put(f"F{r}", lab, 9, BLACK, A("right"))
    put(f"I{r}", f, 10, BLACK, A("right"), MONEY)
    ws.row_dimensions[r].height = 20
ws.row_dimensions[T].height = 28; ws[f"F{T}"].alignment = A("right", "bottom"); ws[f"I{T}"].alignment = A("right", "bottom")
rt = T + 4
ws.row_dimensions[rt].height = 40
put(f"F{rt}", "Total", 10, BLACK, A("right", "bottom")); put(f"I{rt}", f"=I{T+2}+I{T+3}", 18, Y, A("right", "bottom"), MONEY)
under(rt - 1, "FGHI", BLACK)
for r, lab, f, fmt in [(T, "Costos", f"=SUM(M{FI}:M{LI})", MONEY), (T + 1, "Utilidad", f"=I{T+2}-M{T}", MONEY),
                       (T + 3, "Margen", f"=M{T+1}/I{T+2}", "0%")]:
    put(f"L{r}", lab, 9, BLACK, A("right")); put(f"M{r}", f, 10, BLACK, A("right"), fmt)
ws[f"L{T}"].alignment = A("right", "bottom"); ws[f"M{T}"].alignment = A("right", "bottom")
# Observaciones
put(f"B{T}", "Observaciones", 8.5, BLACK, A("left", "bottom"))
ws.merge_cells(f"B{T+1}:D{T+4}"); put(f"B{T+1}", None, 9, BLACK, A("left", "top", True))
# Línea amarilla vertical a la izquierda, de arriba a abajo
last = rt + 1
ws.row_dimensions[last].height = 14
for r in range(1, last + 1):
    b = ws[f"A{r}"].border
    ws[f"A{r}"].border = Border(left=S(Y, "thick"), right=b.right, top=b.top, bottom=b.bottom)
# Impresión
ws.print_area = f"A1:I{last}"
ws.page_setup.paperSize = ws.PAPERSIZE_LETTER; ws.page_setup.orientation = "portrait"
ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
ws.print_options.horizontalCentered = True
ws.page_margins.left = ws.page_margins.right = 0.6; ws.page_margins.top = 0.6; ws.page_margins.bottom = 0.6
ws.freeze_panes = "A15"
wb.save(OUT)
print("ok", OUT)
