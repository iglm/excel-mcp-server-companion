# excel-mcp-server-companion

Companion propio (MIT) de **Lucas Mateo Tabares Franco** para usar de verdad
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
(MIT, © 2025-2026 Haris Musa) con Excel sintético y, después, con trabajo real
no privado. Fork de trabajo: [iglm/excel-mcp-server](https://github.com/iglm/excel-mcp-server).

> Regla de la casa: **sin uso real no hay PR**. Solo se abre PR externo si aparece
> una fricción pequeña, reproducible y probada, revisada por un verificador distinto.
> Nada de datos privados (p. ej. SICA), nada de credenciales en el repo.

```mermaid
flowchart LR
    A[Excel sintético es-CO] --> B[Uso real 14 días]
    B --> C{¿Fricción reproducible?}
    C -- No --> D[Registrar en FRICCIONES.md<br/>y seguir usando]
    C -- Sí, pequeña --> E[Repro mínima + test]
    E --> F[Verificador distinto]
    F --> G[PR externo enfocado]
    B --> H[Comparación celda a celda<br/>LibreOffice re-guardado]
```

## Qué hace

- Reproduce con Excel sintético (formato es-CO) las fricciones reales de
  `excel-mcp-server` antes de proponer cualquier parche aguas arriba.
- Guarda la expectativa probada de cada fricción como script y evidencia
  JSON, para que el arreglo se pueda verificar sin datos privados.
- Mantiene la bitácora de fricciones y el plan de uso real de 14 días.

## Uso

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
python3 scripts/check_text_section.py
```

Todo caso nuevo se reproduce primero con un Excel sintético; si la
fricción es real, pequeña y no está duplicada aguas arriba, se prepara
el parche con verificador distinto del productor.

## Qué se probó el 2026-12-11 (sintético, sin datos privados)

| Prueba | Resultado |
|---|---|
| Hoja `SoloA1` con una sola celda | dimensión `A1:A1` ✅ |
| Hoja `Datos` 4×6 con fórmula `=B*C` | dimensión `A1:F4` ✅ |
| Formato número `#,##0.00` (se lee 1.250,50 en es-CO) | guardado ✅ |
| Formato pesos `[$-es-CO]#,##0` | guardado ✅ |
| Fecha `dd/mm/yyyy`, porcentaje `0.00%` | guardados ✅ |
| Re-guardado LibreOffice + comparación celda a celda | 25 celdas, **0 diferencias** ✅ |

Evidencia: [`evidencia/uso-real-sintetico-2026-12-11.json`](evidencia/uso-real-sintetico-2026-12-11.json)
· Script: [`scripts/uso_real_sintetico.py`](scripts/uso_real_sintetico.py)

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
```

## Estado 2026-12-13 (M-126)

- Fork sincronizado a upstream **2.5.4**. La fricción **F1 quedó resuelta
  upstream** en #319 (`fix(csv): apply the text section when exporting
  formatted text`, 2.5.3): ya no se propone PR por F1. También entraron
  fixes de cálculo FLOOR/CEILING (#321) y MROUND en 2.5.4, útiles para
  fórmulas de finca sin cambiar el contrato del companion.
- Este companion ahora tiene CI propio que corre la expectativa de la
  sección de texto y el uso sintético es-CO en cada cambio.

## Estado 2026-12-12

- PR externo **#318 fusionado** por el mantenedor (etiqueta de idioma en
  formato moneda). Upstream sin issues ni PR abiertos al revisar hoy.
- Fricción **F1** registrada sin PR aún: `export_csv formatted=true` ignora
  la sección de texto `@` (`Café pergamino` con `@" kg"` pierde el « kg»).
  Expectativa probada en `scripts/check_text_section.py`. No se abre PR
  nuevo sin re-reproducir contra el `main` fusionado, verificador distinto
  y compuerta de duplicados/licencia/CONTRIBUTING el mismo día.
- Detalle completo y F2/F3 en [`FRICCIONES.md`](FRICCIONES.md).

## Estructura

- [`FRICCIONES.md`](FRICCIONES.md) — bitácora de fricciones reproducibles (F1/F2/F3 y PR #318 fusionado).
- [`scripts/check_text_section.py`](scripts/check_text_section.py) — expectativa sintética de la sección de texto `@` (F1).
- [`PLAN-14-DIAS.md`](PLAN-14-DIAS.md) — plan de uso real de 14 días.
- [`LICENSE`](LICENSE) — MIT.


## Licencia y crédito

MIT. Autor: **Lucas Mateo Tabares Franco**. Crédito de origen:
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
(MIT, © 2025-2026 Haris Musa), el proyecto que este companion acompaña;
este repositorio no copia su código, solo lo usa y lo verifica.

---

*Cierre (revisión 2026-12-13): activo y en mantenimiento por la casa. Uso: seguir Archivos; todo caso se reproduce con Excel sintético antes de proponer un parche aguas arriba. Sin claves, tokens ni datos privados en este README; los secretos viven fuera del repositorio, en el almacén seguro. Autor: Lucas Mateo Tabares Franco.*
