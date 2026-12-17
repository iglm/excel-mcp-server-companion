<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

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

<!-- donaciones-lucas-mateo -->
## Apoya este proyecto

Este proyecto es gratuito y de código abierto bajo su licencia, y seguirá siéndolo. Si te resulta útil y quieres apoyar el trabajo de Lucas Mateo Tabares Franco, puedes hacer una donación voluntaria. Donar no es requisito para usarlo, no compra funciones ni soporte, y no cambia la licencia.

- **Binance Pay ID (UID de Binance):** `73300140`

<details>
<summary>Donación con criptomonedas</summary>

- **USDT (red BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (red Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (red Tron / TRC20; depósito mínimo >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Usa únicamente la red indicada para cada activo; enviar por otra red puede causar la pérdida de los fondos.
</details>

<!-- donaciones-lucas-mateo -->
## Support this project

This project is free and open source under its license, and it will stay that way. If you find it useful and want to support the work of Lucas Mateo Tabares Franco, you may make a voluntary donation. Donating is not required to use it, does not buy features or support, and does not change the license.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>Cryptocurrency donation</summary>

- **USDT (BEP20 / BNB Smart Chain network):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin network):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 network; minimum deposit >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use only the network shown for each asset; sending on another network may cause loss of funds.
</details>

## Licencia y crédito

MIT. Autor: **Lucas Mateo Tabares Franco**. Crédito de origen:
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
(MIT, © 2025-2026 Haris Musa), el proyecto que este companion acompaña;
este repositorio no copia su código, solo lo usa y lo verifica.

---

*Cierre (revisión 2026-12-13): activo y en mantenimiento por la casa. Uso: seguir Archivos; todo caso se reproduce con Excel sintético antes de proponer un parche aguas arriba. Sin claves, tokens ni datos privados en este README; los secretos viven fuera del repositorio, en el almacén seguro. Autor: Lucas Mateo Tabares Franco.*
