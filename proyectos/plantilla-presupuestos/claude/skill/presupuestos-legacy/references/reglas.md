# Reglas del presupuesto

Cada regla indica su estado. **Definida** significa que viene del formato vigente. **Supuesto** significa que se aplica por defecto mientras se confirma. **Por confirmar** significa que no se aplica hasta que se defina.

| Regla | Valor | Estado |
|---|---|---|
| Comisión de agencia | 10% del subtotal | Definida |
| IVA | 19% del total antes de impuestos | Definida |
| Total por ítem | Valor unitario × cantidad × días | Definida |
| Utilidad | Total antes de impuestos − costos | Definida |
| Margen | Utilidad ÷ total antes de impuestos | Definida |
| Precio sugerido | Costo unitario ÷ (1 − margen objetivo) | Definida |
| Margen objetivo general | 25% | Supuesto |
| Ítems con margen objetivo del 30% | En el formato vigente aparecen en alimentación, transporte y equipo logístico. No hay una regla escrita | Por confirmar |
| Valor unitario cuando no se indica | Precio sugerido redondeado a miles | Supuesto |
| Diseño de la plantilla | Opción C, formal | Supuesto |
| Insumos habituales de un presupuesto | Brief del cliente, cotizaciones de proveedores y presupuestos anteriores | Por confirmar |
| Aprobación antes del envío | Dirección general | Por confirmar |

## Principios

- Nunca inventar costos. Si un costo no aparece en los insumos, la celda queda vacía y se reporta como faltante.
- Todo presupuesto generado es un borrador. Requiere revisión interna antes de enviarse.
- Al cliente se le envía solo el PDF de la parte del cliente. El Excel contiene costos y es de uso interno.
