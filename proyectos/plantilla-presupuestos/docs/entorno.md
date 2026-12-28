# Entorno de diligenciamiento asistido

Define cómo se elaboran los presupuestos con Claude y qué decisiones siguen abiertas.

## Componentes

| Componente | Función | Ubicación |
|---|---|---|
| Proyecto en Claude | Espacio de trabajo con instrucciones, plantilla y reglas | Claude · Presupuestos Legacy |
| Skill `presupuestos-legacy` | Llena la plantilla oficial a partir de los insumos y entrega el Excel con un resumen | `claude/skill/presupuestos-legacy/` |
| Plantilla oficial | Formato del presupuesto | `plantillas/` |
| Reglas | Cálculos, supuestos y pendientes | `claude/skill/presupuestos-legacy/references/reglas.md` |

## Entradas y salidas

| Etapa | Entrada | Origen | Salida |
|---|---|---|---|
| Insumos | Brief, cotizaciones de proveedores, presupuestos anteriores | Correo, WhatsApp, reuniones, archivo | Insumos compartidos en el proyecto de Claude |
| Diligenciamiento | Insumos | Conversación en el proyecto | Borrador en Excel y resumen con supuestos y faltantes |
| Revisión | Borrador y resumen | Responsable del proyecto | Presupuesto aprobado |
| Entrega | Presupuesto aprobado | Excel | PDF al cliente y Excel archivado |

## Decisiones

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
