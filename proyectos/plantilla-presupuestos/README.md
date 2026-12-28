<p align="center">
  <img src="4-recursos/vistas/cliente_A.png" alt="Plantilla de presupuesto" width="480">
</p>

<h1 align="center">Plantilla de presupuestos</h1>

<p align="center">
  Plantilla estándar para la elaboración de presupuestos en Legacy Sports,<br>
  con diligenciamiento manual en Excel o asistido con Claude.
</p>

---

## Contenido

| Carpeta | Para qué sirve |
|---|---|
| [1-plantillas](1-plantillas/) | Las tres propuestas de diseño en Excel y el comparativo en PDF |
| [2-claude](2-claude/) | La skill de presupuestos y las instrucciones del proyecto en Claude |
| [3-documentacion](3-documentacion/) | Estructura y cálculos de la plantilla, flujo de trabajo y decisiones pendientes |
| [4-recursos](4-recursos/) | Formato original, imágenes, generadores y variantes |

## Propuestas de diseño

Las tres comparten la misma estructura del formato vigente y los mismos cálculos.

| A · Sobria | B · Herramienta | C · Formal |
|---|---|---|
| <img src="4-recursos/vistas/cliente_A.png" width="250"> | <img src="4-recursos/vistas/cliente_B.png" width="250"> | <img src="4-recursos/vistas/cliente_C.png" width="250"> |
| Documento limpio en blanco y negro. Courier New | Herramienta de Excel con bloques y encabezados de color. Poppins Medium | Cada campo en un recuadro, como una factura formal. Arial |

## Cómo se usa

```mermaid
flowchart LR
    E[Insumos<br/>brief, cotizaciones,<br/>presupuestos anteriores] --> M[Manual<br/>en Excel]
    E --> C[Asistido<br/>en Claude]
    M --> B[Borrador .xlsx]
    C --> B
    B --> R{Revisión interna}
    R -- Aprobado --> P[PDF para el cliente]
```

- **Manual.** Se copia la plantilla de `1-plantillas`, se diligencia y se exporta a PDF. El detalle está en `3-documentacion/estructura-y-calculos.md`.
- **Asistido.** En el proyecto Presupuestos Legacy de Claude se comparten los insumos y la skill entrega el borrador en Excel con un resumen de supuestos y faltantes. La configuración está en `2-claude/instrucciones-proyecto.md`.

En los dos casos, al cliente se le envía solo el PDF. El Excel contiene costos y es de uso interno.

## Estado

| Tema | Estado |
|---|---|
| Propuestas de diseño | Tres propuestas listas. Selección pendiente |
| Skill de presupuestos | Lista y probada con un presupuesto real |
| Proyecto en Claude | Instrucciones listas. Creación en curso |
| Reglas de margen e insumos | Por confirmar. Ver `3-documentacion/flujo-y-entorno.md` |
