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

## Pendiente honesto

La ejecución del servidor MCP upstream (instalar/correr su código) quedó **en pausa
por una alerta de seguridad del entorno** sobre el contenido clonado; no se ejecutó.
El siguiente paso es correr `scripts/mcp_probe.py` contra el servidor ya instalado
por la vía oficial (`uvx excel-mcp-server`) cuando Lucas lo autorice expresamente,
y registrar ahí las fricciones reales de las herramientas MCP (`create_workbook`,
`write_range`, `describe_sheet`, `read_range` con `formatted=true`).

## Archivos

- [`FRICCIONES.md`](FRICCIONES.md) — bitácora de fricciones reproducibles (vacía = ninguna probada aún).
- [`PLAN-14-DIAS.md`](PLAN-14-DIAS.md) — plan de uso real de 14 días.
- [`LICENSE`](LICENSE) — MIT.
