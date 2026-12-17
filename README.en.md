<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# excel-mcp-server-companion

An in-house companion (MIT) by **Lucas Mateo Tabares Franco** for genuinely using
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
(MIT, © 2025-2026 Haris Musa) with synthetic Excel files and, later, with real non-private
work. Working fork: [iglm/excel-mcp-server](https://github.com/iglm/excel-mcp-server).

> House rule: **no real use, no PR**. An external PR is opened only if a small,
> reproducible, tested friction appears, reviewed by a different verifier.
> No private data (e.g. SICA), no credentials in the repo.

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

## What it does

- Reproduces, with synthetic Excel files (es-CO format), the real frictions of
  `excel-mcp-server` before proposing any upstream patch.
- Stores the tested expectation for each friction as a script and JSON
  evidence, so the fix can be verified without private data.
- Keeps the friction log and the 14-day real-use plan.

## Usage

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
python3 scripts/check_text_section.py
```

Every new case is first reproduced with a synthetic Excel file; if the
friction is real, small, and not duplicated upstream, the patch is prepared
with a verifier different from the producer.

## What was tested on 2026-12-11 (synthetic, no private data)

| Test | Result |
|---|---|
| Sheet `SoloA1` with a single cell | dimension `A1:A1` ✅ |
| Sheet `Datos` 4×6 with formula `=B*C` | dimension `A1:F4` ✅ |
| Number format `#,##0.00` (reads 1.250,50 in es-CO) | saved ✅ |
| Pesos format `[$-es-CO]#,##0` | saved ✅ |
| Date `dd/mm/yyyy`, percentage `0.00%` | saved ✅ |
| LibreOffice re-save + cell-by-cell comparison | 25 cells, **0 differences** ✅ |

Evidence: [`evidencia/uso-real-sintetico-2026-12-11.json`](evidencia/uso-real-sintetico-2026-12-11.json)
· Script: [`scripts/uso_real_sintetico.py`](scripts/uso_real_sintetico.py)

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
```

## Status 2026-12-13 (M-126)

- Fork synced to upstream **2.5.4**. Friction **F1 was resolved
  upstream** in #319 (`fix(csv): apply the text section when exporting
  formatted text`, 2.5.3): no PR is proposed for F1 anymore. Fixes for
  FLOOR/CEILING calculation (#321) and MROUND also landed in 2.5.4, useful for
  farm formulas without changing the companion's contract.
- This companion now has its own CI that runs the text-section expectation
  and the synthetic es-CO use on every change.

## Status 2026-12-12

- External PR **#318 merged** by the maintainer (language tag in currency
  format). Upstream with no open issues or PRs when checked today.
- Friction **F1** recorded with no PR yet: `export_csv formatted=true` ignores
  the `@` text section (`Café pergamino` with `@" kg"` loses the " kg").
  Tested expectation in `scripts/check_text_section.py`. No new PR is opened
  without re-reproducing against the merged `main`, a different verifier,
  and the duplicates/license/CONTRIBUTING gate on the same day.
- Full detail and F2/F3 in [`FRICCIONES.md`](FRICCIONES.md).

## Structure

- [`FRICCIONES.md`](FRICCIONES.md) — log of reproducible frictions (F1/F2/F3 and merged PR #318).
- [`scripts/check_text_section.py`](scripts/check_text_section.py) — synthetic expectation for the `@` text section (F1).
- [`PLAN-14-DIAS.md`](PLAN-14-DIAS.md) — 14-day real-use plan.
- [`LICENSE`](LICENSE) — MIT.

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

## License and credit

MIT. Author: **Lucas Mateo Tabares Franco**. Source credit:
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
(MIT, © 2025-2026 Haris Musa), the project this companion accompanies;
this repository does not copy its code, it only uses and verifies it.

---

*Closing (review 2026-12-13): active and maintained in-house. Use: follow Files; every case is reproduced with synthetic Excel before proposing an upstream patch. No keys, tokens, or private data in this README; secrets live outside the repository, in the secure vault. Author: Lucas Mateo Tabares Franco.*
