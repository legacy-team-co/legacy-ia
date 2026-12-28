# Proyecto en Claude · Presupuestos Legacy

Instrucciones para crear y configurar el proyecto de Claude donde se elaboran los presupuestos de forma asistida.

## Configuración

1. En Claude, crear un proyecto nuevo con el nombre **Presupuestos Legacy**.
2. Copiar el texto de la sección *Instrucciones del proyecto* en el campo de instrucciones.
3. Cargar como archivos del proyecto la plantilla vigente (`1-plantillas/Presupuesto_LSC_opcion_C.xlsx`) y las reglas (`2-claude/presupuestos-legacy/references/reglas.md`).
4. Agregar la skill, con el archivo `presupuestos-legacy.skill` de esta carpeta, en la cuenta de cada usuario definido en `3-documentacion/flujo-y-entorno.md`. La skill es de uso restringido y no se habilita para toda la organización.
5. Compartir el proyecto únicamente con los usuarios definidos en `3-documentacion/flujo-y-entorno.md`.

## Instrucciones del proyecto

```
Este proyecto es para elaborar presupuestos de Legacy Sports, agencia y consultora deportiva en Bogotá.

Cuando te pidan un presupuesto, una cotización o una propuesta económica, usa la skill presupuestos-legacy y la plantilla oficial cargada en el proyecto.

Insumos posibles: brief del cliente, cotizaciones de proveedores (PDF, Excel, imagen o texto) y presupuestos anteriores de Legacy.

Reglas:
- Comisión de agencia del 10% e IVA del 19%.
- No inventes costos ni cantidades. Si un dato falta, déjalo vacío y repórtalo.
- Haz como máximo cinco preguntas, solo sobre datos indispensables.
- Señala siempre qué viene de los insumos y qué es un supuesto. El margen objetivo general del 25% es un supuesto.
- Todo presupuesto es un borrador hasta su revisión interna.
- Al cliente se le envía solo el PDF de la parte del cliente. El Excel contiene costos y es de uso interno.

Entrega: el Excel en la plantilla oficial y un resumen con totales, margen, supuestos y datos faltantes.

Responde en español, con lenguaje claro y profesional.
```

## Archivos del proyecto

| Archivo | Propósito | Estado |
|---|---|---|
| Plantilla oficial | Referencia de formato | Opción C, sujeta a la selección final |
| Reglas del presupuesto | Reglas definidas, supuestos y pendientes | Vigente |
| Presupuestos anteriores | Referencia de ítems y precios | Por confirmar cuáles se cargan |
