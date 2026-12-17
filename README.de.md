<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# excel-mcp-server-companion

Eigener Companion (MIT) von **Lucas Mateo Tabares Franco**, um
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
(MIT, © 2025-2026 Haris Musa) wirklich zu nutzen: mit synthetischen Excel-Dateien und später mit echter,
nicht privater Arbeit. Arbeits-Fork: [iglm/excel-mcp-server](https://github.com/iglm/excel-mcp-server).

> Hausregel: **ohne echte Nutzung kein PR**. Ein externer PR wird nur geöffnet, wenn eine kleine,
> reproduzierbare und getestete Reibung auftritt, geprüft von einem anderen Verifizierer.
> Keine privaten Daten (z. B. SICA), keine Zugangsdaten im Repo.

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

## Was er tut

- Reproduziert mit synthetischen Excel-Dateien (Format es-CO) die echten Reibungen von
  `excel-mcp-server`, bevor irgendein Upstream-Patch vorgeschlagen wird.
- Bewahrt die getestete Erwartung jeder Reibung als Skript und JSON-Beleg,
  damit die Korrektur ohne private Daten verifiziert werden kann.
- Führt das Reibungsprotokoll und den Plan für 14 Tage echte Nutzung.

## Nutzung

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
python3 scripts/check_text_section.py
```

Jeder neue Fall wird zuerst mit einer synthetischen Excel-Datei reproduziert; ist die
Reibung echt, klein und upstream nicht doppelt vorhanden, wird der
Patch mit einem anderen Verifizierer als dem Produzenten vorbereitet.

## Was am 2026-12-11 getestet wurde (synthetisch, ohne private Daten)

| Test | Ergebnis |
|---|---|
| Blatt `SoloA1` mit einer einzigen Zelle | Dimension `A1:A1` ✅ |
| Blatt `Datos` 4×6 mit Formel `=B*C` | Dimension `A1:F4` ✅ |
| Zahlenformat `#,##0.00` (liest sich 1.250,50 in es-CO) | gespeichert ✅ |
| Pesos-Format `[$-es-CO]#,##0` | gespeichert ✅ |
| Datum `dd/mm/yyyy`, Prozent `0.00%` | gespeichert ✅ |
| LibreOffice erneut gespeichert + Vergleich Zelle für Zelle | 25 Zellen, **0 Unterschiede** ✅ |

Beleg: [`evidencia/uso-real-sintetico-2026-12-11.json`](evidencia/uso-real-sintetico-2026-12-11.json)
· Skript: [`scripts/uso_real_sintetico.py`](scripts/uso_real_sintetico.py)

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
```

## Stand 2026-12-13 (M-126)

- Fork mit Upstream **2.5.4** synchronisiert. Reibung **F1 wurde upstream
  gelöst** in #319 (`fix(csv): apply the text section when exporting
  formatted text`, 2.5.3): für F1 wird kein PR mehr vorgeschlagen. Auch kamen
  Korrekturen der FLOOR/CEILING-Berechnung (#321) und MROUND in 2.5.4 hinzu, nützlich für
  Hofformeln, ohne den Vertrag des Companions zu ändern.
- Dieser Companion hat jetzt eine eigene CI, die bei jeder Änderung die Erwartung
  des Textabschnitts und die synthetische es-CO-Nutzung ausführt.

## Stand 2026-12-12

- Externer PR **#318 vom Maintainer gemergt** (Sprachkennzeichen im
  Währungsformat). Upstream bei der heutigen Prüfung ohne offene Issues oder PRs.
- Reibung **F1** noch ohne PR protokolliert: `export_csv formatted=true` ignoriert
  den `@`-Textabschnitt (`Café pergamino` mit `@" kg"` verliert das „ kg“).
  Getestete Erwartung in `scripts/check_text_section.py`. Kein neuer PR ohne
  erneute Reproduktion gegen den gemergten `main`, einen anderen Verifizierer
  und die Duplikate-/Lizenz-/CONTRIBUTING-Prüfung am selben Tag.
- Vollständiges Detail und F2/F3 in [`FRICCIONES.md`](FRICCIONES.md).

## Struktur

- [`FRICCIONES.md`](FRICCIONES.md) — Protokoll reproduzierbarer Reibungen (F1/F2/F3 und gemergter PR #318).
- [`scripts/check_text_section.py`](scripts/check_text_section.py) — synthetische Erwartung des `@`-Textabschnitts (F1).
- [`PLAN-14-DIAS.md`](PLAN-14-DIAS.md) — Plan für 14 Tage echte Nutzung.
- [`LICENSE`](LICENSE) — MIT.

<!-- donaciones-lucas-mateo -->
## Dieses Projekt unterstützen

Dieses Projekt ist unter seiner Lizenz kostenlos und Open Source und wird es bleiben. Wenn es dir nützlich ist und du die Arbeit von Lucas Mateo Tabares Franco unterstützen möchtest, kannst du freiwillig spenden. Eine Spende ist keine Voraussetzung für die Nutzung, kauft keine Funktionen oder keinen Support und ändert die Lizenz nicht.

- **Binance Pay ID (Binance-UID):** `73300140`

<details>
<summary>Kryptowährungs-Spende</summary>

- **USDT (BEP20- / BNB-Smart-Chain-Netzwerk):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin-Netzwerk):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron- / TRC20-Netzwerk; Mindesteinzahlung >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Verwende nur das für jeden Vermögenswert angegebene Netzwerk; das Senden über ein anderes Netzwerk kann zum Verlust der Mittel führen.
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

## Lizenz und Quellenangabe

MIT. Autor: **Lucas Mateo Tabares Franco**. Quellenangabe:
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
(MIT, © 2025-2026 Haris Musa), das Projekt, das dieser Companion begleitet;
dieses Repository kopiert seinen Code nicht, es nutzt und verifiziert ihn nur.

---

*Abschluss (Überprüfung 2026-12-13): aktiv und vom Haus gepflegt. Nutzung: Dateien folgen; jeder Fall wird mit synthetischem Excel reproduziert, bevor ein Upstream-Patch vorgeschlagen wird. Keine Schlüssel, Token oder privaten Daten in diesem README; Geheimnisse leben außerhalb des Repositorys im sicheren Tresor. Autor: Lucas Mateo Tabares Franco.*
