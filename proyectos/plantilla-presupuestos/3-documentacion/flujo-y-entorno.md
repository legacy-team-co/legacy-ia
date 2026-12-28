# Flujo de trabajo y entorno

Describe cómo se elabora un presupuesto, de dónde sale la información en cada etapa, cómo funciona el camino asistido con Claude y qué decisiones siguen abiertas.

## Flujo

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

## Entradas y salidas por etapa

| Etapa | Entradas | Origen de la información | Salida | Herramienta |
|---|---|---|---|---|
| 1. Recepción de insumos | Brief del cliente, cotizaciones de proveedores y presupuestos anteriores similares | Correo, WhatsApp, reuniones y archivo de presupuestos | Insumos reunidos para el presupuesto | Correo, WhatsApp, OneDrive |
| 2a. Diligenciamiento manual | Insumos de la etapa 1 | El responsable los transcribe en la plantilla | Borrador del presupuesto en Excel | Plantilla en Excel |
| 2b. Diligenciamiento asistido | Insumos de la etapa 1, en texto o como archivos adjuntos | Se comparten en la conversación con Claude | Borrador del presupuesto en Excel, con la lista de supuestos y datos faltantes | Claude, con la plantilla como referencia |
| 3. Revisión interna | Borrador del presupuesto y lista de supuestos | Responsable del proyecto | Presupuesto aprobado, con precios y márgenes validados | Plantilla en Excel |
| 4. Exportación | Presupuesto aprobado | Plantilla en Excel | PDF con la información para el cliente | Excel, exportar a PDF |
| 5. Entrega y archivo | PDF y Excel aprobados | Responsable del proyecto | PDF enviado al cliente y Excel archivado en la carpeta del proyecto | Correo, OneDrive |

## Entorno en Claude

### Componentes

| Componente | Función | Ubicación |
|---|---|---|
| Proyecto en Claude | Espacio de trabajo con instrucciones, plantilla y reglas | Claude · Presupuestos Legacy |
| Skill `presupuestos-legacy` | Llena la plantilla oficial a partir de los insumos y entrega el Excel con un resumen | `2-claude/` |
| Plantilla oficial | Formato del presupuesto | `1-plantillas/` |
| Reglas | Cálculos, supuestos y pendientes | `2-claude/presupuestos-legacy/references/reglas.md` |

### Decisiones

| Tema | Definición actual | Estado |
|---|---|---|
| Usuarios | Dirección general y liderazgo de estrategia de IA, únicamente | Definido |
| Acceso a la skill y al proyecto | Restringido a los usuarios definidos. La skill se agrega en la cuenta de cada uno y no se habilita para la organización | Definido |
| Diseño de la plantilla | Opción C, formal | Supuesto, sujeto a selección final |
| Margen objetivo general | 25% | Supuesto |
| Ítems con margen del 30% | Sin regla escrita | Por confirmar |
| Insumos habituales | Brief, cotizaciones y presupuestos anteriores | Por confirmar |
| Aprobación antes del envío | Dirección general | Por confirmar |
| Almacenamiento de los archivos | Carpeta del proyecto en OneDrive | Por confirmar |
| Presupuestos anteriores de referencia | Sin seleccionar | Por confirmar |
