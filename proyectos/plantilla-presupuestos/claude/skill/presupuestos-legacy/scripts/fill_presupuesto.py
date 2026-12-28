"""Genera un presupuesto de Legacy Sports en Excel a partir de un archivo JSON.

Usa la plantilla formal (opción C): mismo esquema y mismas fórmulas del formato vigente.
La parte del cliente va en las columnas A a I (área de impresión) y la parte interna en K a M.

Uso:
    python3 fill_presupuesto.py datos.json salida.xlsx [logo.png]

Estructura del JSON (ver examples/ejemplo.json):
{
  "numero": 1, "cotizacion": "C602", "fecha": "2026-12-22",
  "cliente": "BETPLAY", "producto": "...", "fecha_evento": "...", "ciudad": "...", "gerente": "...",
  "observaciones": "...",
  "margen_objetivo": 0.25,
  "items": [
    {"item": 1, "descripcion": "...", "cantidad": 6, "dias": 1,
     "costo_unitario": 1500000, "valor_unitario": 1990000, "margen_objetivo": 0.25}
  ]
}
- valor_unitario es opcional. Si falta, se usa el precio sugerido redondeado a miles.
- margen_objetivo del ítem es opcional. Si falta, se usa el general.
- costo_unitario puede faltar. En ese caso la celda queda vacía para completarla en la revisión.
"""
import sys, json, math, datetime as dt, os
import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from openpyxl.drawing.image import Image as XLImage

COMISION, IVA = 0.10, 0.19          # tomados del formato vigente
FN, BLACK, TINT = "Arial", "000000", "FDF1D6"
MONEY = '"$"#,##0'
SD = Side(style="thin", color=BLACK)
GRID = Border(left=SD, right=SD, top=SD, bottom=SD)


def F(size=10): return Font(name=FN, size=size, color=BLACK)
def A(h="left", v="center", wrap=False, indent=1): return Alignment(horizontal=h, vertical=v, wrap_text=wrap, indent=indent)
def fill(c): return PatternFill("solid", start_color=c, end_color=c)


def precio_sugerido(costo, margen):
    return costo / (1 - margen)


def build(d, out, logo=None):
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

    def field(rng, val, size=10, al=None, fmt=None, tint=False):
        if ":" in rng: ws.merge_cells(rng)
        cell(rng.split(":")[0], val, size, al, fmt, tint)
        for row in ws[rng if ":" in rng else f"{rng}:{rng}"]:
            for c in row:
                c.border = GRID
                if tint: c.fill = fill(TINT)

    if logo and os.path.exists(logo):
        img = XLImage(logo); img.width, img.height = 84, 66; ws.add_image(img, "A1")
    ws.row_dimensions[1].height = 26; ws.row_dimensions[2].height = 26
    ws.merge_cells("A3:G5"); cell("A3", "Presupuesto", 18, A("left", "bottom", indent=0))
    fecha = dt.date.fromisoformat(d["fecha"]) if d.get("fecha") else dt.date.today()
    for i, (lab, val, fmt) in enumerate([("No.", d.get("numero"), "0"), ("Cotización", d.get("cotizacion"), "@"),
                                         ("Fecha", fecha, "dd/mm/yyyy")]):
        r = 3 + i
        field(f"H{r}", lab, 9, tint=True); field(f"I{r}", val, 10, A("right"), fmt)
        ws.row_dimensions[r].height = 19
    ws.row_dimensions[6].height = 20
    field("A6:D6", "Legacy Sports Consulting SAS", 9); field("E6:G6", "NIT 901004650-4", 9, A("center", indent=0))
    field("H6:I6", "Contacto 322 284 1532", 9, A("right"))
    ws.row_dimensions[7].height = 28
    field("A7:I7", d.get("cliente"), 13)
    ws.row_dimensions[8].height = 8
    for i, (lab, key) in enumerate([("Producto", "producto"), ("Fecha", "fecha_evento"), ("Ciudad", "ciudad"),
                                    ("Gerente de proyecto", "gerente")]):
        r = 9 + i
        field(f"A{r}:D{r}", lab, 9, tint=True); field(f"E{r}:I{r}", d.get(key), 10)
        ws.row_dimensions[r].height = 19
    for rng, t, al in [("A13", "Ítem", "center"), ("B13:E13", "Descripción", "left"), ("F13", "Cant.", "center"),
                       ("G13", "Días", "center"), ("H13", "Valor unitario", "right"), ("I13", "Total", "right"),
                       ("K13", "Precio sugerido", "right"), ("L13", "Costo unitario", "right"), ("M13", "Costo total", "right")]:
        field(rng, t, 9, A(al, indent=0 if al == "center" else 1), tint=True)
    ws.row_dimensions[13].height = 24
    ws.row_dimensions[14].height = 21
    field("A14:I14", "=E9", 9.5)

    margen_gral = d.get("margen_objetivo", 0.25)
    FI = 15
    items = d.get("items", [])
    for k, it in enumerate(items):
        r = FI + k
        m = it.get("margen_objetivo", margen_gral)
        costo = it.get("costo_unitario")
        vu = it.get("valor_unitario")
        if vu is None and isinstance(costo, (int, float)):
            vu = int(round(precio_sugerido(costo, m), -3))
        field(f"A{r}", it.get("item", k + 1), 9.5, A("center", indent=0))
        field(f"B{r}:E{r}", it.get("descripcion"), 9.5, A("left", wrap=True))
        field(f"F{r}", it.get("cantidad"), 9.5, A("center", indent=0)); field(f"G{r}", it.get("dias", 1), 9.5, A("center", indent=0))
        field(f"H{r}", vu, 9.5, A("right"), MONEY)
        field(f"I{r}", f'=IF(OR(H{r}="",F{r}="",G{r}=""),"",H{r}*F{r}*G{r})', 9.5, A("right"), MONEY)
        field(f"K{r}", f'=IF(L{r}="","",L{r}/{1 - m:.2f})', 9.5, A("right"), MONEY)
        field(f"L{r}", costo, 9.5, A("right"), MONEY)
        field(f"M{r}", f'=IF(OR(L{r}="",F{r}="",G{r}=""),"",L{r}*F{r}*G{r})', 9.5, A("right"), MONEY)
        ws.row_dimensions[r].height = 30 if len(str(it.get("descripcion", ""))) > 45 else 22
    LI = FI + max(len(items), 1) - 1
    T = LI + 1
    tot = [("Subtotal", f"=SUM(I{FI}:I{LI})"), ("Comisión agencia", f"=I{T}*{COMISION}"),
           ("Total antes de impuestos", f"=SUM(I{T}:I{T+1})"), ("IVA", f"=I{T+2}*{IVA}"), ("Total", f"=I{T+2}+I{T+3}")]
    for i, (lab, f) in enumerate(tot):
        r = T + i; big = i == 4
        field(f"F{r}:H{r}", lab, 11 if big else 9.5, A("right"), tint=True)
        field(f"I{r}", f, 12 if big else 10, A("right"), MONEY, tint=big)
        ws.row_dimensions[r].height = 28 if big else 20
    for r, lab, f, fmt in [(T, "Costos", f"=SUM(M{FI}:M{LI})", MONEY), (T + 1, "Utilidad", f"=I{T+2}-M{T}", MONEY),
                           (T + 3, "Margen", f'=IF(I{T+2}=0,"",M{T+1}/I{T+2})', "0%")]:
        field(f"K{r}:L{r}", lab, 9.5, A("right"), tint=True); field(f"M{r}", f, 10, A("right"), fmt)
    field(f"A{T}:D{T}", "Observaciones", 9, tint=True)
    field(f"A{T+1}:D{T+4}", d.get("observaciones"), 9, A("left", "top", True))
    last = T + 5
    ws.row_dimensions[last].height = 10
    ws.print_area = f"A1:I{last}"
    ws.page_setup.paperSize = ws.PAPERSIZE_LETTER; ws.page_setup.orientation = "portrait"
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_options.horizontalCentered = True
    ws.page_margins.left = ws.page_margins.right = 0.6; ws.page_margins.top = 0.6; ws.page_margins.bottom = 0.6
    ws.freeze_panes = "A15"
    wb.save(out)

    # Resumen calculado en Python para informarlo en el chat (el Excel conserva las fórmulas)
    sub = sum((it_vu(it, margen_gral) or 0) * (it.get("cantidad") or 0) * (it.get("dias", 1) or 0) for it in items)
    costos = sum((it.get("costo_unitario") or 0) * (it.get("cantidad") or 0) * (it.get("dias", 1) or 0)
                 for it in items if isinstance(it.get("costo_unitario"), (int, float)))
    tai = sub * (1 + COMISION)
    total = tai * (1 + IVA)
    faltan = [it.get("item", i + 1) for i, it in enumerate(items) if not isinstance(it.get("costo_unitario"), (int, float))]
    return {"subtotal": round(sub), "total_antes_impuestos": round(tai), "total": round(total),
            "costos": round(costos), "utilidad": round(tai - costos),
            "margen": round((tai - costos) / tai, 4) if tai else None, "items_sin_costo": faltan}


def it_vu(it, margen_gral):
    vu = it.get("valor_unitario")
    c = it.get("costo_unitario")
    if vu is None and isinstance(c, (int, float)):
        vu = int(round(precio_sugerido(c, it.get("margen_objetivo", margen_gral)), -3))
    return vu


if __name__ == "__main__":
    datos, salida = sys.argv[1], sys.argv[2]
    logo = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(__file__), "..", "assets", "logo.png")
    with open(datos, encoding="utf-8") as f:
        d = json.load(f)
    print(json.dumps(build(d, salida, logo), ensure_ascii=False, indent=2))
