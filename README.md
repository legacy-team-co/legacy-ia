<p align="center">
  <img src="marca/logos/logo_legacy_color_transp.png" alt="Legacy Sports" width="150">
</p>

<h1 align="center">Legacy IA</h1>

<p align="center">
  Repositorio de los proyectos de inteligencia artificial de Legacy Sports.<br>
  Reúne las herramientas, plantillas y planes con los que la IA se integra a la operación de la agencia.
</p>

---

## Proyectos

| Proyecto | Descripción | Estado |
|---|---|---|
| [Plantilla de presupuestos](proyectos/plantilla-presupuestos/) | Plantilla estándar para la elaboración de presupuestos, con tres propuestas de diseño | En revisión |
| [Plan de acción](proyectos/plan-de-accion/) | Plan de trabajo de IA por frentes, con cronograma | Versión de cierre 2026 |
| [Experiencias](proyectos/experiencias/) | Formalización de la línea de experiencias: RNT, oferta y página web | En curso |

## Estructura

```
legacy-ia/
├── marca/                      Recursos de marca compartidos
│   ├── logos/
│   └── tipografia/
└── proyectos/
    ├── plantilla-presupuestos/
    ├── plan-de-accion/
    └── experiencias/
```

## Convenciones

- Cada proyecto vive en su propia carpeta dentro de `proyectos/` y tiene un README que explica su propósito, su contenido y su uso.
- Los recursos de marca se mantienen únicamente en `marca/` y los proyectos los referencian desde allí.
- Los archivos de origen se conservan sin modificaciones en la carpeta `original/` de cada proyecto.
- Cada cambio se registra con un commit que describe qué se modificó y con qué propósito.
