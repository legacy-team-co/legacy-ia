---
name: presupuestos-legacy
description: Arma un presupuesto de Legacy Sports en la plantilla oficial de Excel a partir de un brief, cotizaciones de proveedores o un presupuesto anterior. Úsala cuando pidan un presupuesto, una cotización o una propuesta económica para un cliente de Legacy.
---

# Presupuestos Legacy

Convierte los insumos de un proyecto en un borrador de presupuesto en la plantilla oficial de Legacy Sports. El resultado es un Excel con la parte del cliente (columnas A a I) y la parte interna (columnas K a M), más un resumen con supuestos y datos faltantes para la revisión interna.

Antes de empezar, lee `references/reglas.md`. Ahí está cada regla con su estado (definida, supuesto o por confirmar).

## Entradas

Acepta cualquiera de estos insumos, solos o combinados.

- Brief del cliente, en texto, correo o notas de reunión.
- Cotizaciones de proveedores, en PDF, Excel, imagen o texto.
- Un presupuesto anterior de Legacy en Excel, como referencia de ítems y precios.

## Proceso

1. **Leer los insumos** y extraer los datos del encabezado (cliente, producto, fecha del evento, ciudad, gerente de proyecto, número y código de cotización) y los ítems (descripción, cantidad, días, costo unitario y, si existe, valor unitario para el cliente).
2. **Preguntar solo lo indispensable.** Si faltan datos que impiden armar el presupuesto, haz como máximo cinco preguntas en un solo mensaje. Lo que no sea indispensable se deja vacío y se reporta.
3. **Armar el JSON** con la estructura de `examples/ejemplo.json`. No inventes costos ni cantidades. Si un costo falta, omite `costo_unitario` en ese ítem.
4. **Generar el Excel** con el script:
   ```bash
   python3 scripts/fill_presupuesto.py datos.json "Presupuesto_<cliente>_<cotizacion>.xlsx"
   ```
   El script imprime un resumen con subtotal, total, costos, utilidad, margen e ítems sin costo.
5. **Entregar** el Excel y un resumen breve con los totales, el margen y una lista de supuestos y datos faltantes. Separa lo que salió de los insumos de lo que se asumió.

## Reglas clave

- Comisión de agencia del 10% e IVA del 19%, como en el formato vigente.
- Si no se indica el valor unitario para el cliente, se usa el precio sugerido con el margen objetivo, redondeado a miles. El margen objetivo general es un supuesto (25%) y debe señalarse como tal en el resumen.
- Todo presupuesto es un borrador hasta su revisión interna.
- Recuerda en el resumen que al cliente se le envía solo el PDF. El Excel contiene costos.

## Salida

- `Presupuesto_<cliente>_<cotizacion>.xlsx` con la plantilla oficial, fórmulas activas y área de impresión limitada a la parte del cliente.
- Resumen en el chat con totales, margen, supuestos y faltantes.
