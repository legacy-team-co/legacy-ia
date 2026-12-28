<p align="center">
  <img src="vistas/cliente_A.png" alt="Plantilla de presupuesto, opción A" width="500">
</p>

<h1 align="center">Plantilla de presupuestos</h1>

<p align="center">
  Plantilla estándar para la elaboración de presupuestos en Legacy Sports.<br>
  Conserva la estructura del formato vigente y la presenta en tres propuestas de diseño.
</p>

---

## Resumen

La plantilla funciona en una sola hoja de Excel. Las columnas A a I contienen la información para el cliente y las columnas K a M la información de uso interno. El área de impresión está limitada a la parte del cliente, de modo que el PDF que se envía nunca incluye costos ni márgenes.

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

### Cálculos

| Concepto | Fórmula |
|---|---|
| Total por ítem | Valor unitario × cantidad × días |
| Comisión de agencia | 10% del subtotal |
| IVA | 19% del total antes de impuestos |
| Precio sugerido | Costo unitario ÷ 0,75. En los ítems con margen objetivo del 30%, costo unitario ÷ 0,7 |
| Utilidad | Total antes de impuestos − costos |
| Margen | Utilidad ÷ total antes de impuestos |

## Propuestas de diseño

Las tres propuestas comparten la misma estructura y los mismos cálculos. Difieren únicamente en su tratamiento visual.

| | A · Sobria | B · Herramienta | C · Formal |
|---|---|---|---|
| Concepto | Documento limpio en blanco y negro | Herramienta de Excel con franja de título, bloques de información y encabezados de color | Cada campo en un recuadro, con la lógica de una factura o un formulario oficial |
| Tipografía | Courier New | Poppins Medium | Arial |
| Color | Negro | Carbón, con el nombre del producto sobre amarillo claro | Recuadros negros y etiquetas en amarillo claro |

La propuesta B tiene una variante con el amarillo de la marca como color principal, disponible en `plantillas/variantes/`.

<p align="center">
  <img src="vistas/cliente_A.png" alt="Opción A" width="260">
  <img src="vistas/cliente_B.png" alt="Opción B" width="260">
  <img src="vistas/cliente_C.png" alt="Opción C" width="260">
</p>

Vista completa de la hoja de trabajo, con el bloque de uso interno a la derecha.

<p align="center">
  <img src="vistas/trabajo_B.png" alt="Hoja de trabajo, opción B" width="780">
</p>

## Flujo de trabajo

El presupuesto puede diligenciarse de forma manual en Excel o de forma asistida con Claude. Los dos caminos parten de los mismos insumos y llegan al mismo archivo, que sigue el mismo proceso de revisión y entrega.

```mermaid
flowchart LR
    subgraph E[Entradas]
        I1[Brief del cliente]
        I2[Cotizaciones de proveedores]
        I3[Presupuestos anteriores]
    end
    E --> M[Diligenciamiento manual<br/>en Excel]
    E --> C[Diligenciamiento asistido<br/>en Claude]
    M --> B[Borrador del presupuesto<br/>.xlsx]
    C --> B
    C --> S[Supuestos y datos<br/>faltantes]
    S --> R
    B --> R{Revisión interna}
    R -- Ajustes --> B
    R -- Aprobado --> P[PDF para el cliente]
    R -- Aprobado --> X[Excel interno<br/>archivado]
```

### Entradas y salidas por etapa

| Etapa | Entradas | Origen de la información | Salida | Herramienta |
|---|---|---|---|---|
| 1. Recepción de insumos | Brief del cliente, cotizaciones de proveedores y presupuestos anteriores similares | Correo, WhatsApp, reuniones y archivo de presupuestos | Insumos reunidos para el presupuesto | Correo, WhatsApp, OneDrive |
| 2a. Diligenciamiento manual | Insumos de la etapa 1 | El responsable los transcribe en la plantilla | Borrador del presupuesto en Excel | Plantilla en Excel |
| 2b. Diligenciamiento asistido | Insumos de la etapa 1, en texto o como archivos adjuntos | Se comparten en la conversación con Claude | Borrador del presupuesto en Excel, con la lista de supuestos y datos faltantes | Claude, con la plantilla como referencia |
| 3. Revisión interna | Borrador del presupuesto y lista de supuestos | Responsable del proyecto | Presupuesto aprobado, con precios y márgenes validados | Plantilla en Excel |
| 4. Exportación | Presupuesto aprobado | Plantilla en Excel | PDF con la información para el cliente | Excel, exportar a PDF |
| 5. Entrega y archivo | PDF y Excel aprobados | Responsable del proyecto | PDF enviado al cliente y Excel archivado en la carpeta del proyecto | Correo, OneDrive |

### Paso a paso en Excel

1. Crear una copia de la plantilla seleccionada.
2. Completar el encabezado y los datos del cliente y del proyecto.
3. Registrar un ítem por fila. Si se requieren más filas, se insertan dentro de la tabla y los totales se actualizan automáticamente.
4. Registrar el costo unitario de cada ítem en el bloque de uso interno y revisar el margen.
5. Exportar a PDF. El área de impresión incluye solo la información para el cliente.
6. Enviar al cliente únicamente el PDF. El archivo de Excel contiene información de costos y es de uso interno.

## Contenido de la carpeta

```
plantilla-presupuestos/
├── original/      Formato vigente, sin modificaciones
├── plantillas/    Propuestas en Excel, comparativo en PDF y variantes
├── vistas/        Imágenes de referencia de cada propuesta
├── scripts/       Generadores de las plantillas
├── claude/        Skill y configuración del proyecto en Claude
└── docs/          Entorno y decisiones del flujo de trabajo
```

## Requisitos

- Microsoft Excel para Windows o Mac.
- La propuesta B requiere la tipografía Poppins instalada en el equipo, disponible en `marca/tipografia/`. Excel no incorpora las tipografías dentro del archivo. Las propuestas A y C usan tipografías incluidas en Office.

## Generación de las plantillas

Las propuestas A y B se generan con `build_plantilla.py` y la C con `build_plantilla_formal.py`.

```bash
python3 scripts/build_plantilla.py ../../marca/logos/logo_legacy_color_transp.png plantillas/Presupuesto_LSC_opcion_B.xlsx B ../../marca/logos/logo_legacy_blanco.png
python3 scripts/build_plantilla_formal.py ../../marca/logos/logo_legacy_color_transp.png plantillas/Presupuesto_LSC_opcion_C.xlsx
```

## Diligenciamiento asistido en Claude

El camino asistido funciona con dos piezas. La skill `presupuestos-legacy` llena la plantilla oficial a partir de los insumos y entrega el Excel con un resumen de totales, margen, supuestos y datos faltantes. El proyecto **Presupuestos Legacy** en Claude reúne las instrucciones, la plantilla y las reglas. El acceso a ambos está restringido a los usuarios definidos en `docs/entorno.md`.

| Recurso | Ubicación |
|---|---|
| Skill | `claude/skill/presupuestos-legacy/` |
| Configuración del proyecto | `claude/proyecto/instrucciones.md` |
| Entorno y decisiones pendientes | `docs/entorno.md` |

## Próximos pasos

- [ ] Selección de la propuesta de diseño.
- [x] Documentación del flujo de trabajo y del entorno.
- [x] Skill de diligenciamiento asistido.
- [ ] Creación del proyecto en Claude y carga de la skill en las cuentas de los usuarios definidos.
- [ ] Confirmación de las decisiones pendientes en `docs/entorno.md`.
