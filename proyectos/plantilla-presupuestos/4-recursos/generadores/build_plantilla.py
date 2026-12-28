"""Plantilla de presupuesto Legacy, con el esquema del formato original de Legacy.

Una sola hoja. Columnas A a I = lo que ve el cliente (área de impresión).
Columnas K a M = parte interna (precio sugerido, costos, utilidad y margen), fuera del área de impresión.
Uso: python3 build_v5.py <logo> <salida.xlsx> <A|B|C>
"""
import sys, datetime as dt
import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.drawing.image import Image as XLImage

LOGO, OUT, THEME = sys.argv[1], sys.argv[2], sys.argv[3]
LOGO_W = sys.argv[4] if len(sys.argv) > 4 else None   # logo blanco, para la franja de la opción B
BLACK, Y, YL = "000000", "F9AE00", "FBE3A8"
FN = {"A": "Courier New", "B": "Poppins Medium", "C": "Poppins Medium"}[THEME]
UNI = THEME == "A"                      # en A todo va a un solo tamaño
def F(size=10, color=BLACK): return Font(name=FN, size=10 if UNI else size, color=color)
def S(c=BLACK, s="thin"): return Side(style=s, color=c)
def A(h="left", v="center", wrap=False, indent=0): return Alignment(horizontal=h, vertical=v, wrap_text=wrap, indent=indent)
def fill(c): return PatternFill("solid", start_color=c, end_color=c)
MONEY = '"$"#,##0'
DARK, PANEL, HAIR = "222222", "F7F5F0", "E4DED2"
ACC = {"A": BLACK, "B": Y, "C": Y}[THEME]          # color de las líneas de acento
RULE = {"A": BLACK, "B": HAIR, "C": HAIR}[THEME]   # líneas finas entre filas
HEAD_FILL = {"A": None, "B": DARK, "C": Y}[THEME]  # encabezado de la tabla
HEAD_TXT = {"A": BLACK, "B": "FFFFFF", "C": BLACK}[THEME]
BAND_FILL = {"A": None, "B": "FCE9BF", "C": "FCE9BF"}[THEME]  # franja del producto, como la del original
TOT_FILL = {"A": None, "B": DARK, "C": Y}[THEME]
TOT_TXT = {"A": BLACK, "B": "FFFFFF", "C": BLACK}[THEME]
def box(cells_rows, cols, color=HAIR):
    """Marco fino alrededor de un bloque, como las tarjetas de una herramienta de Excel."""
    r0, r1 = cells_rows; c0, c1 = cols[0], cols[-1]
    for r in range(r0, r1 + 1):
        for col in cols:
            b = ws[f"{col}{r}"].border
            ws[f"{col}{r}"].border = Border(left=S(color) if col == c0 else b.left, right=S(color) if col == c1 else b.right,
                                            top=S(color) if r == r0 else b.top, bottom=S(color) if r == r1 else b.bottom)

items = [  # hoja CALI 2 del formato original
    (2, "Vuelos Bog - Cali - Bog (equipo BetPlay)", 6, 1, 1990000, 1500000, 0.75),
    (5, "Hotel - habitaciones Sencillas una noche", 6, 1, 560000, 325000, 0.75),
    (7, "Alimentación e hidratación (Grupo Cali). Incluye almuerzo y estadio. Experiencia VIP", 20, 1, 300000, 230000, 0.7),
    (8, "Transportes Grupo completo en Cali", 1, 1, 2100000, "=437500*3", 0.7),
    (9, "Equipo Logístico y atención", 1, 1, 4500000, 3200000, 0.7),
]

wb = openpyxl.Workbook()
ws = wb.active; ws.title = "Presupuesto"
ws.sheet_view.showGridLines = False
for k, w in {"A": 8, "B": 14, "C": 11, "D": 11, "E": 11, "F": 8, "G": 8, "H": 17, "I": 21,
             "J": 4, "K": 17, "L": 17, "M": 19}.items():
    ws.column_dimensions[k].width = w

def put(ref, val, size=10, color=BLACK, al=None, fmt=None):
    c = ws[ref]; c.value = val; c.font = F(size, color); c.alignment = al or A()
    if fmt: c.number_format = fmt
    return c

# ---- 1 a 2. Logo (en B va sobre una franja oscura, como el título de una herramienta de Excel) ----
if THEME == "B":
    for r in (1, 2):
        for col in "ABCDEFGHI": ws[f"{col}{r}"].fill = fill(DARK)
    img = XLImage(LOGO_W); img.width, img.height = 70, 52
    ws.add_image(img, "A1")
    ws.merge_cells("F1:I2"); put("F1", "Propuesta económica", 9, "FFFFFF", A("right", "center"))
else:
    img = XLImage(LOGO); img.width, img.height = 84, 66
    ws.add_image(img, "A1")
ws.row_dimensions[1].height = 24 if THEME == "B" else 26
ws.row_dimensions[2].height = 24 if THEME == "B" else 26

# ---- 3 a 5. Título y datos de la cotización ----
ws.merge_cells("A3:G5"); put("A3", "Presupuesto", 20, BLACK, A("left", "bottom"))
for i, (lab, val, fmt) in enumerate([("No.", 1, "0"), ("Cotización", "C602", "@"), ("Fecha", dt.date(2026, 12, 22), "dd/mm/yyyy")]):
    r = 3 + i
    put(f"H{r}", lab, 9, BLACK, A("right")); put(f"I{r}", val, 10, BLACK, A("right", indent=1 if THEME != "A" else 0), fmt)
    ws.row_dimensions[r].height = 18
ws.row_dimensions[3].height = 26 if THEME == "B" else 18

# ---- 6. Datos de Legacy ----
ws.merge_cells("A6:D6"); put("A6", "Legacy Sports Consulting SAS", 9, BLACK, A("left", "bottom"))
ws.merge_cells("E6:G6"); put("E6", "NIT 901004650-4", 9, BLACK, A("center", "bottom"))
ws.merge_cells("H6:I6"); put("H6", "Contacto 322 284 1532", 9, BLACK, A("right", "bottom"))
for col in "ABCDEFGHI": ws[f"{col}6"].border = Border(bottom=S(ACC if THEME != "B" else DARK, "thin"))
ws.row_dimensions[6].height = 22

# ---- 7. Cliente ----
ws.row_dimensions[7].height = 34
ws.merge_cells("A7:I7"); put("A7", "BETPLAY", 14, BLACK, A("left", "bottom"))
ws.row_dimensions[8].height = 8

# ---- 9 a 12. Datos del proyecto (en B y C, una tarjeta) ----
for i, (lab, val) in enumerate([("Producto", "EXP. PARTIDO COL VS CHILE"), ("Fecha", "NOVIEMBRE 2026"),
                                ("Ciudad", "CALI"), ("Gerente de proyecto", "Pedro Aguirre")]):
    r = 9 + i
    ws.merge_cells(f"A{r}:D{r}"); put(f"A{r}", lab, 9, BLACK, A("left", indent=1 if THEME != "A" else 0))
    ws.merge_cells(f"E{r}:I{r}"); put(f"E{r}", val, 10)
    ws.row_dimensions[r].height = 20 if THEME != "A" else 18
    if THEME != "A":
        for col in "ABCDEFGHI": ws[f"{col}{r}"].fill = fill(PANEL)
if THEME != "A": box((9, 12), "ABCDEFGHI")

# ---- 13. Encabezado de la tabla ----
HR = 13
hdr = [("A", "Ítem", "center"), ("B", "Descripción", "left"), ("F", "Cant.", "center"), ("G", "Días", "center"),
       ("H", "Valor unitario", "right"), ("I", "Total", "right")]
ws.merge_cells(f"B{HR}:E{HR}")
for col, t, al in hdr:
    put(f"{col}{HR}", t, 9, HEAD_TXT, A(al, "bottom" if THEME == "A" else "center", indent=1 if col in "IB" and THEME != "A" else 0))
for col in "ABCDEFGHI":
    c = ws[f"{col}{HR}"]
    if HEAD_FILL: c.fill = fill(HEAD_FILL)
    else: c.border = Border(top=S(BLACK), bottom=S(BLACK))
ws.row_dimensions[HR].height = 30 if THEME == "A" else 26
for col, t in [("K", "Precio sugerido"), ("L", "Costo unitario"), ("M", "Costo total")]:
    put(f"{col}{HR}", t, 9, HEAD_TXT, A("right", "bottom" if THEME == "A" else "center", indent=1 if THEME != "A" else 0))
    if HEAD_FILL: ws[f"{col}{HR}"].fill = fill(HEAD_FILL)
    else: ws[f"{col}{HR}"].border = Border(top=S(BLACK), bottom=S(BLACK))

# ---- 14. Franja del producto (en el original es una franja de color) ----
ws.merge_cells(f"A{HR+1}:I{HR+1}"); put(f"A{HR+1}", "=E9", 9.5, BLACK, A("left", "center", indent=1))
for col in "ABCDEFGHI":
    if BAND_FILL: ws[f"{col}{HR+1}"].fill = fill(BAND_FILL)
    else: ws[f"{col}{HR+1}"].border = Border(bottom=S(RULE, "hair"))
ws.row_dimensions[HR + 1].height = 22

# ---- Ítems ----
FI = HR + 2
for k, (n, d, q, dd, vu, cu, fac) in enumerate(items):
    r = FI + k
    ws.merge_cells(f"B{r}:E{r}")
    for col, v in zip("ABFGH", (n, d, q, dd, vu)): ws[f"{col}{r}"] = v
    ws[f"I{r}"] = f"=H{r}*F{r}*G{r}"
    ws[f"L{r}"] = cu; ws[f"K{r}"] = f"=L{r}/{fac}"; ws[f"M{r}"] = f"=L{r}*F{r}*G{r}"
    for col in "ABCDEFGHIKLM":
        c = ws[f"{col}{r}"]; c.font = F(9.5)
        c.alignment = A({"A": "center", "B": "left", "F": "center", "G": "center"}.get(col, "right"), "center",
                        col == "B", 1 if (col in "IKLM" or (col == "B" and THEME != "A")) else 0)
        if col in "HIKLM": c.number_format = MONEY
        c.border = Border(bottom=S(RULE, "hair" if THEME == "A" else "thin"))
        if col in "KLM" and THEME != "A": c.fill = fill(PANEL)
    ws.row_dimensions[r].height = 30
LI = FI + len(items) - 1

# ---- Totales (justo debajo de los ítems, como en el original) ----
T = LI + 1
tot = [("Subtotal", f"=SUM(I{FI}:I{LI})"), ("Comisión agencia", f"=I{T}*0.1"), ("Total antes de impuestos", f"=SUM(I{T}:I{T+1})"),
       ("IVA", f"=I{T+2}*0.19"), ("Total", f"=I{T+2}+I{T+3}")]
for i, (lab, f) in enumerate(tot):
    r = T + i
    ws.merge_cells(f"F{r}:H{r}"); put(f"F{r}", lab, 9.5, BLACK, A("right"))
    put(f"I{r}", f, 10, BLACK, A("right", indent=1), MONEY)
    ws.row_dimensions[r].height = 21
    if THEME != "A" and i < 4:
        for col in "FGHI": ws[f"{col}{r}"].fill = fill(PANEL)
ws.row_dimensions[T].height = 24
rt = T + 4
ws.row_dimensions[rt].height = 30
ws[f"F{rt}"].font = F(11, TOT_TXT); ws[f"I{rt}"].font = F(13, TOT_TXT)
if TOT_FILL:
    for col in "FGHI": ws[f"{col}{rt}"].fill = fill(TOT_FILL)
    box((T, rt), "FGHI")
else:
    ws[f"I{rt}"].border = Border(top=S(BLACK), bottom=S(BLACK, "double"))
# interno junto a los totales
for r, lab, f, fmt in [(T, "Costos", f"=SUM(M{FI}:M{LI})", MONEY), (T + 1, "Utilidad", f"=I{T+2}-M{T}", MONEY),
                       (T + 3, "Margen", f"=M{T+1}/I{T+2}", "0%")]:
    put(f"L{r}", lab, 9.5, BLACK, A("right")); put(f"M{r}", f, 10, BLACK, A("right", indent=1 if THEME != "A" else 0), fmt)
if THEME != "A":
    for r in range(T, T + 4):
        for col in "KLM": ws[f"{col}{r}"].fill = fill(PANEL)
    box((T, T + 3), "KLM")

# ---- Observaciones ----
put(f"A{T}", "Observaciones", 9, BLACK, A("left", "bottom" if THEME == "A" else "center", indent=1 if THEME != "A" else 0))
ws.merge_cells(f"A{T+1}:D{T+4}"); put(f"A{T+1}", None, 9, BLACK, A("left", "top", True, 1 if THEME != "A" else 0))
if THEME != "A": box((T, T + 4), "ABCD")

# ---- Impresión: solo la parte del cliente ----
last = rt + 1
ws.row_dimensions[last].height = 10
ws.print_area = f"A1:I{last}"
ws.page_setup.paperSize = ws.PAPERSIZE_LETTER; ws.page_setup.orientation = "portrait"
ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
ws.print_options.horizontalCentered = True
ws.page_margins.left = ws.page_margins.right = 0.6; ws.page_margins.top = 0.6; ws.page_margins.bottom = 0.6
ws.freeze_panes = "A15"
wb.save(OUT)
print("ok", OUT)
