# Fricciones reproducibles

Estado 2026-12-11: **ninguna fricción probada todavía**. Por eso no se abrió PR externo.

| Fecha | Herramienta | Qué se intentó | Qué pasó | Repro mínima | ¿Duplicado upstream? | Decisión |
|---|---|---|---|---|---|---|
| 2026-12-11 | — (sintético openpyxl+LibreOffice) | dimensión A1, formatos es-CO, comparación celda a celda | 25 celdas, 0 diferencias | `scripts/uso_real_sintetico.py` | es-CO: 0 issues; decimal comma: #304/#305 ya cerrados | seguir usando |
| 2026-12-11 | servidor MCP upstream | ejecutar el servidor clonado | **no ejecutado**: alerta de seguridad del entorno sobre el contenido clonado | — | — | esperar autorización expresa de Lucas para correrlo por vía oficial |

Regla: una fricción solo pasa a PR si es pequeña, reproducible con archivo sintético,
tiene test, no duplica un issue/PR upstream y la revisa un verificador distinto de quien la encontró.
