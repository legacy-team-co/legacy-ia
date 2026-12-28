<p align="center">
  <img src="vistas/cliente_D.png" alt="Vista de la plantilla, opción D" width="520">
</p>

<h1 align="center">Plantilla de presupuestos</h1>

<p align="center">
  La plantilla con la que Legacy arma sus presupuestos.<br>
  Conserva el esquema del formato que diseñó Pedro y lo presenta en cuatro diseños para escoger.
</p>

---

## En una línea

Una sola hoja de Excel. A la izquierda está lo que ve el cliente y a la derecha lo que es solo de Legacy. El PDF que se envía sale únicamente con la parte del cliente.

## El esquema de Pedro

La plantilla respeta la estructura del formato original fila por fila. Así cualquiera que ya lo usaba lo reconoce de inmediato.

| Filas | Bloque | Columnas A a I, lo que ve el cliente | Columnas K a M, solo Legacy |
|---|---|---|---|
| 1 a 2 | Logo | Logo de Legacy | |
| 3 a 5 | Encabezado | Título, número, cotización y fecha | |
| 6 | Legacy | Razón social, NIT y contacto | |
| 7 | Cliente | Nombre del cliente | |
| 9 a 12 | Proyecto | Producto, fecha, ciudad y gerente de proyecto | |
| 13 | Tabla | Ítem, descripción, cantidad, días, valor unitario y total | Precio sugerido, costo unitario y costo total |
| 14 | Producto | Franja con el nombre del producto | |
| 15 en adelante | Ítems | Una fila por ítem, las que haga falta | El costo de cada ítem |
| Justo después | Totales | Subtotal, comisión de agencia, total antes de impuestos, IVA y total | Costos, utilidad y margen |
| Al lado | Observaciones | Notas para el cliente | |

### Cálculos

| Concepto | Fórmula |
|---|---|
| Total por ítem | Valor unitario × cantidad × días |
| Comisión de agencia | 10% del subtotal |
| IVA | 19% del total antes de impuestos |
| Precio sugerido | Costo unitario ÷ 0,75, o ÷ 0,7 en los ítems que así lo tenían en el original |
| Utilidad | Total antes de impuestos − costos |
| Margen | Utilidad ÷ total antes de impuestos |

## Las cuatro opciones

Las cuatro tienen el mismo esquema y los mismos cálculos. Lo único que cambia es el diseño.

| | A · Sobria | B · Herramienta | C · Formal | D · Diseño |
|---|---|---|---|---|
| Idea | Un documento limpio, en blanco y negro | Una herramienta de Excel profesional, con franja de título, tarjetas y encabezados de color | Cada dato en su recuadro, como una factura o un formulario oficial | La más editorial, con mucho aire, título y cliente grandes y una línea amarilla vertical que recorre el documento |
| Letra | Courier New | Poppins Medium | Arial | Century Gothic |
| Color | Solo negro | Carbón para el título, la tabla y el total, con la franja del producto en amarillo claro | Recuadros negros finos y amarillo muy claro en las etiquetas | Negro, con el amarillo en la línea vertical, el nombre del producto y el total |

La opción B toma como referencia el diseño de las herramientas que construyen firmas de consultoría en Excel. Tiene una variante con el amarillo de Legacy como color principal, en `plantillas/variantes/`.

<p align="center">
  <img src="vistas/cliente_A.png" alt="Opción A" width="200">
  <img src="vistas/cliente_B.png" alt="Opción B" width="200">
  <img src="vistas/cliente_C.png" alt="Opción C" width="200">
  <img src="vistas/cliente_D.png" alt="Opción D" width="200">
</p>

Así se ve la hoja completa mientras se trabaja, con la parte interna a la derecha.

<p align="center">
  <img src="vistas/trabajo_B.png" alt="Vista de trabajo, opción B" width="780">
</p>

## Cómo se usa

```mermaid
flowchart LR
    A[Nuevo presupuesto] --> B[Llenar encabezado y datos del cliente]
    B --> C[Agregar los ítems con su costo]
    C --> D{¿El margen está bien?}
    D -- No --> C
    D -- Sí --> E[Exportar a PDF]
    E --> F[Enviar al cliente]
```

1. Se abre una copia de la plantilla escogida.
2. Se llenan el encabezado y los datos del cliente y del proyecto.
3. Se agrega un ítem por fila. Si se necesitan más filas, se insertan dentro de la tabla y los totales se ajustan solos.
4. En las columnas K a M se escribe el costo de cada ítem y se revisa el margen.
5. Se exporta a PDF. Solo sale la parte del cliente, porque el área de impresión llega hasta la columna I.
6. Al cliente se le envía el PDF y nunca el Excel, porque el Excel lleva los costos.

## Carpetas

```
plantilla-presupuestos/
├── original/      El formato de Pedro, sin cambios
├── plantillas/    Las cuatro opciones en Excel, el PDF para comparar y las variantes
├── vistas/        Imágenes de cada opción
├── scripts/       El programa que genera las plantillas
└── docs/          Entorno y flujo de trabajo (en construcción)
```

## Para regenerar una opción

Las opciones A y B salen de `build_plantilla.py`, la C de `build_plantilla_formal.py` y la D de `build_plantilla_diseno.py`.

```bash
python3 scripts/build_plantilla.py ../../marca/logos/logo_legacy_color_transp.png plantillas/Presupuesto_LSC_opcion_B.xlsx B ../../marca/logos/logo_legacy_blanco.png
python3 scripts/build_plantilla_formal.py ../../marca/logos/logo_legacy_color_transp.png plantillas/Presupuesto_LSC_opcion_C.xlsx
python3 scripts/build_plantilla_diseno.py ../../marca/logos/logo_legacy_color_transp.png plantillas/Presupuesto_LSC_opcion_D.xlsx
```

La opción B necesita Poppins instalada en el computador donde se abre el Excel, porque Excel no guarda la letra dentro del archivo. Está en `marca/tipografia/`. Las opciones A, C y D usan letras que vienen con Office, así que se ven igual en cualquier computador.

## Lo que sigue

- [ ] Pedro escoge una opción.
- [ ] Definir el entorno y el flujo de trabajo en `docs/`.
- [ ] Llenado automático desde la plantilla.
- [ ] Llenado desde el chat con Claude.
- [ ] Subir a OneDrive o GitHub cuando haya acceso.
