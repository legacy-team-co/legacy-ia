# Estructura y cálculos de la plantilla

## Estructura

La plantilla mantiene, fila por fila, la estructura del formato vigente. Esto facilita la adopción por parte del equipo.

| Filas | Bloque | Columnas A a I · Cliente | Columnas K a M · Uso interno |
|---|---|---|---|
| 1 a 2 | Logo | Logo de Legacy Sports | |
| 3 a 5 | Encabezado | Título, número, cotización y fecha | |
| 6 | Empresa | Razón social, NIT y contacto | |
| 7 | Cliente | Nombre del cliente | |
| 9 a 12 | Proyecto | Producto, fecha, ciudad y gerente de proyecto | |
| 13 | Tabla | Ítem, descripción, cantidad, días, valor unitario y total | Precio sugerido, costo unitario y costo total |
| 14 | Producto | Franja con el nombre del producto | |
| 15 en adelante | Ítems | Una fila por ítem, según se requiera | Costo de cada ítem |
| A continuación | Totales | Subtotal, comisión de agencia, total antes de impuestos, IVA y total | Costos, utilidad y margen |
| Al lado de los totales | Observaciones | Notas para el cliente | |

## Cálculos

| Concepto | Fórmula |
|---|---|
| Total por ítem | Valor unitario × cantidad × días |
| Comisión de agencia | 10% del subtotal |
| IVA | 19% del total antes de impuestos |
| Precio sugerido | Costo unitario ÷ 0,75. En los ítems con margen objetivo del 30%, costo unitario ÷ 0,7 |
| Utilidad | Total antes de impuestos − costos |
| Margen | Utilidad ÷ total antes de impuestos |

## Uso en Excel

1. Crear una copia de la plantilla seleccionada.
2. Completar el encabezado y los datos del cliente y del proyecto.
3. Registrar un ítem por fila. Si se requieren más filas, se insertan dentro de la tabla y los totales se actualizan automáticamente.
4. Registrar el costo unitario de cada ítem en el bloque de uso interno y revisar el margen.
5. Exportar a PDF. El área de impresión incluye solo la información para el cliente.
6. Enviar al cliente únicamente el PDF. El archivo de Excel contiene información de costos y es de uso interno.

## Requisitos

- Microsoft Excel para Windows o Mac.
- La propuesta B requiere la tipografía Poppins instalada en el equipo, disponible en `marca/tipografia/` en la raíz del repositorio. Excel no incorpora las tipografías dentro del archivo. Las propuestas A y C usan tipografías incluidas en Office.

## Generación de las plantillas

Los generadores están en `4-recursos/generadores/`. Se ejecutan desde la carpeta del proyecto.

```bash
python3 4-recursos/generadores/build_plantilla.py ../../marca/logos/logo_legacy_color_transp.png 1-plantillas/Presupuesto_LSC_opcion_A.xlsx A
python3 4-recursos/generadores/build_plantilla.py ../../marca/logos/logo_legacy_color_transp.png 1-plantillas/Presupuesto_LSC_opcion_B.xlsx B ../../marca/logos/logo_legacy_blanco.png
python3 4-recursos/generadores/build_plantilla_formal.py ../../marca/logos/logo_legacy_color_transp.png 1-plantillas/Presupuesto_LSC_opcion_C.xlsx
```
