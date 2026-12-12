# Fricciones reproducibles

Estado 2026-12-12: **una fricción probada, corregida upstream y fusionada** (PR #318).

| Fecha | Herramienta | Qué se intentó | Qué pasó | Repro mínima | ¿Duplicado upstream? | Decisión |
|---|---|---|---|---|---|---|
| 2026-12-11 | — (sintético openpyxl+LibreOffice) | dimensión A1, formatos es-CO, comparación celda a celda | 25 celdas, 0 diferencias | `scripts/uso_real_sintetico.py` | es-CO: 0 issues; decimal comma: #304/#305 ya cerrados | seguir usando |
| 2026-12-12 | `export_csv formatted=true` / `TEXT()` | formato moneda con etiqueta de idioma `[$$-es-CO]#,##0`, `[$$-en-US]#,##0.00` | error inesperado sin archivo (ValueError sin capturar al parsear el código tras `-` como LCID hex) | sintético 2.5.2, ver PR | 0 issues abiertos upstream al revisar | **PR #318 fusionado** 2026-12-12: etiqueta inglesa formatea, otra lengua da el rechazo claro `formatted=false` |
| 2026-12-11 | servidor MCP upstream | ejecutar el servidor clonado | **no ejecutado**: alerta de seguridad del entorno sobre el contenido clonado | — | — | esperar autorización expresa de Lucas para correrlo por vía oficial |

Regla: una fricción solo pasa a PR si es pequeña, reproducible con archivo sintético,
tiene test, no duplica un issue/PR upstream y la revisa un verificador distinto de quien la encontró.
