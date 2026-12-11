# Plan de uso real — 14 días (2026-12-12 a 2026-12-25)

1. **Días 1-2:** autorizar y correr el servidor por vía oficial (`uvx excel-mcp-server stdio --allow-dir <carpeta sintética>`); `mcp_probe.py`: crear libro, escribir rango es-CO, `describe_sheet` (dimensión A1), `read_range formatted=true`.
2. **Días 3-7:** un Excel real no privado por día (plantillas, cálculos de ejemplo, presupuestos ficticios); comparar celda a celda contra LibreOffice en cada entrega.
3. **Días 8-11:** formatos es-CO a fondo: pesos, fechas, porcentaje, CSV con coma decimal (`import_csv`), fórmulas con resultados guardados.
4. **Días 12-14:** consolidar FRICCIONES.md; si hay una fricción pequeña probada y sin duplicado, test + verificador distinto + PR enfocado siguiendo CONTRIBUTING upstream (`ruff`, `pyright`, `pytest`, línea en CHANGELOG, Conventional Commits). Si no hay fricción, se declara así: usar sin PR también es un resultado válido.
