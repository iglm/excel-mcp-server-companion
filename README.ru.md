<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# excel-mcp-server-companion

Собственный компаньон (MIT) **Lucas Mateo Tabares Franco** для настоящего использования
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
(MIT, © 2025-2026 Haris Musa) с синтетическими файлами Excel, а затем с реальной
неприватной работой. Рабочий форк: [iglm/excel-mcp-server](https://github.com/iglm/excel-mcp-server).

> Правило дома: **нет реального использования — нет PR**. Внешний PR открывается, только если появляется
> небольшое, воспроизводимое и проверенное трение, рассмотренное другим проверяющим.
> Никаких приватных данных (напр. SICA), никаких учётных данных в репозитории.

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

## Что он делает

- Воспроизводит с синтетическими файлами Excel (формат es-CO) реальные трения
  `excel-mcp-server`, прежде чем предлагать любой патч в апстрим.
- Хранит проверенное ожидание каждого трения как скрипт и JSON-доказательство,
  чтобы исправление можно было проверить без приватных данных.
- Ведёт журнал трений и план реального использования на 14 дней.

## Использование

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
python3 scripts/check_text_section.py
```

Каждый новый случай сначала воспроизводится с синтетическим файлом Excel; если
трение настоящее, небольшое и не дублируется в апстриме, патч готовится
с проверяющим, отличным от производителя.

## Что проверялось 2026-12-11 (синтетически, без приватных данных)

| Проверка | Результат |
|---|---|
| Лист `SoloA1` с одной ячейкой | размер `A1:A1` ✅ |
| Лист `Datos` 4×6 с формулой `=B*C` | размер `A1:F4` ✅ |
| Числовой формат `#,##0.00` (читается 1.250,50 в es-CO) | сохранён ✅ |
| Формат песо `[$-es-CO]#,##0` | сохранён ✅ |
| Дата `dd/mm/yyyy`, процент `0.00%` | сохранены ✅ |
| Пересохранение LibreOffice + сравнение по ячейкам | 25 ячеек, **0 различий** ✅ |

Доказательство: [`evidencia/uso-real-sintetico-2026-12-11.json`](evidencia/uso-real-sintetico-2026-12-11.json)
· Скрипт: [`scripts/uso_real_sintetico.py`](scripts/uso_real_sintetico.py)

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
```

## Состояние 2026-12-13 (M-126)

- Форк синхронизирован с апстримом **2.5.4**. Трение **F1 решено в апстриме**
  в #319 (`fix(csv): apply the text section when exporting
  formatted text`, 2.5.3): PR по F1 больше не предлагается. В 2.5.4 также вошли
  исправления расчёта FLOOR/CEILING (#321) и MROUND, полезные для
  фермерских формул без изменения контракта компаньона.
- У этого компаньона теперь есть собственная CI, которая при каждом изменении запускает ожидание
  текстовой секции и синтетическое использование es-CO.

## Состояние 2026-12-12

- Внешний PR **#318 слит** мейнтейнером (языковая метка в
  валютном формате). В апстриме при сегодняшней проверке нет открытых issues и PR.
- Трение **F1** записано пока без PR: `export_csv formatted=true` игнорирует
  текстовую секцию `@` (`Café pergamino` с `@" kg"` теряет « kg»).
  Проверенное ожидание в `scripts/check_text_section.py`. Новый PR не открывается без
  повторного воспроизведения на слитом `main`, другого проверяющего
  и ворот дубликатов/лицензии/CONTRIBUTING в тот же день.
- Полные детали и F2/F3 в [`FRICCIONES.md`](FRICCIONES.md).

## Структура

- [`FRICCIONES.md`](FRICCIONES.md) — журнал воспроизводимых трений (F1/F2/F3 и слитый PR #318).
- [`scripts/check_text_section.py`](scripts/check_text_section.py) — синтетическое ожидание текстовой секции `@` (F1).
- [`PLAN-14-DIAS.md`](PLAN-14-DIAS.md) — план реального использования на 14 дней.
- [`LICENSE`](LICENSE) — MIT.

<!-- donaciones-lucas-mateo -->
## Поддержать этот проект

Этот проект бесплатен и имеет открытый исходный код по своей лицензии и останется таким. Если он полезен вам и вы хотите поддержать работу Lucas Mateo Tabares Franco, вы можете сделать добровольное пожертвование. Пожертвование не требуется для использования, не покупает функции или поддержку и не меняет лицензию.

- **Binance Pay ID (UID Binance):** `73300140`

<details>
<summary>Пожертвование криптовалютой</summary>

- **USDT (сеть BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (сеть Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (сеть Tron / TRC20; минимальный депозит >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Используйте только сеть, указанную для каждого актива; отправка по другой сети может привести к потере средств.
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

## Лицензия и указание источника

MIT. Автор: **Lucas Mateo Tabares Franco**. Указание источника:
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
(MIT, © 2025-2026 Haris Musa) — проект, который сопровождает этот компаньон;
этот репозиторий не копирует его код, а только использует и проверяет его.

---

*Закрытие (проверка 2026-12-13): активен и поддерживается домом. Использование: следовать «Файлам»; каждый случай воспроизводится с синтетическим Excel, прежде чем предлагать патч в апстрим. Никаких ключей, токенов и приватных данных в этом README; секреты живут вне репозитория, в безопасном хранилище. Автор: Lucas Mateo Tabares Franco.*
