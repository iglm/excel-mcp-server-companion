# Fricciones reproducibles

Estado 2026-12-11: **ninguna fricción probada todavía**. Por eso no se abrió PR externo.

| Fecha | Herramienta | Qué se intentó | Qué pasó | Repro mínima | ¿Duplicado upstream? | Decisión |
|---|---|---|---|---|---|---|
| 2026-12-11 | — (sintético openpyxl+LibreOffice) | dimensión A1, formatos es-CO, comparación celda a celda | 25 celdas, 0 diferencias | `scripts/uso_real_sintetico.py` | es-CO: 0 issues; decimal comma: #304/#305 ya cerrados | seguir usando |
| 2026-12-11 | servidor MCP upstream | ejecutar el servidor clonado | **no ejecutado**: alerta de seguridad del entorno sobre el contenido clonado | — | — | esperar autorización expresa de Lucas para correrlo por vía oficial |

Regla: una fricción solo pasa a PR si es pequeña, reproducible con archivo sintético,
tiene test, no duplica un issue/PR upstream y la revisa un verificador distinto de quien la encontró.

## Actualización 2026-12-12 (API, sintético, sin ejecutar código upstream)

- **PR #318 fusionado**: `haris-musa/excel-mcp-server#318`
  «fix(calc): read a language tag in a currency number format» consta
  `closed / merged: true` (actualizado 2026-12-12T07:32:54Z). No se
  duplica ni se insiste; cuenta como PR externo fusionado.
- **Upstream sin issues ni PR abiertos** al revisar hoy (0/0), licencia
  MIT y CONTRIBUTING vigente (uv sync; ruff format/check, pyright,
  pytest; regenerar TOOLS.md si cambia una herramienta). Notificaciones
  silenciadas (`subscribed: false, ignored: true`). Sin propuestas
  abiertas que clasificar para este companion en esta pasada.
- **F1 registrada, sin PR aún**: `export_csv formatted=true` ignora la
  sección de texto `@` (reproducida 2026-12-11 con libro sintético en
  2.5.2: `Café pergamino` con `@" kg"` exporta sin « kg»; TEXT() del
  propio servidor y LibreOffice sí decoran). Expectativa escrita y
  probada en este companion: `scripts/check_text_section.py` (6 casos +
  escape de fórmulas, todo verde, sin ejecutar código upstream).
  Búsqueda de duplicados hoy: «text section export_csv» solo devuelve
  el cerrado #290 (elapsed-time, otro caso). **No se abrió PR nuevo**
  porque la compuerta completa no se cumplió hoy: falta re-reproducir
  contra el `main` actual ya fusionado y un verificador distinto del
  productor; el parche mínimo propuesto sigue en el informe de la
  tanda 2. Abrirlo sin eso violaría la regla de la casa.
- **F2 duraciones**: `[h]:mm` se lee en segundos sin documentar
  (151200 por 1.75); es decisión de contrato del mantenedor. Familia
  elapsed-time ya tratada upstream en #287/#288/#290 (cerrados), así
  que no se propone parche a ciegas: a lo sumo issue de documentación
  si Lucas lo decide.
- **F3 etiqueta de idioma en fecha/sin moneda**: misma familia del
  #318 ya fusionado; queda [por verificar] contra el código fusionado
  antes de afirmar que sigue viva. No PR nuevo por esta vía.

## Actualización 2026-12-13 (M-126, sincronización upstream 2.5.4)

- **F1 resuelta upstream**: #319 aplicó la sección de texto al exportar
  CSV formateado y salió en 2.5.3. Se cierra F1 sin PR propio; la
  expectativa `scripts/check_text_section.py` queda como regresión en CI.
- Fixes de cálculo integrados por sincronización: FLOOR/CEILING con
  número ya en múltiplo (#321) y MROUND con cociente a mitad como Excel
  (2.5.4). Sin fricción nueva registrada en esta pasada.
