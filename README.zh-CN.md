<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# excel-mcp-server-companion

这是 **Lucas Mateo Tabares Franco** 自制的配套项目（MIT），用于真正使用
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
（MIT，© 2025-2026 Haris Musa）：先使用合成的 Excel 文件，之后再用于非私人的真实
工作。工作分支：[iglm/excel-mcp-server](https://github.com/iglm/excel-mcp-server)。

> 本项目的规则：**没有真实使用，就没有 PR**。只有出现小而可复现、经过测试的
> 摩擦点，并由另一位验证者审查后，才会提交外部 PR。
> 仓库中不放私人数据（例如 SICA），也不放凭据。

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

## 它做什么

- 在提出任何上游补丁之前，先用合成 Excel 文件（es-CO 格式）复现
  `excel-mcp-server` 的真实摩擦点。
- 把每个摩擦点经过测试的预期保存为脚本和 JSON 证据，
  这样无需私人数据也能验证修复。
- 维护摩擦点日志和 14 天真实使用计划。

## 使用方法

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
python3 scripts/check_text_section.py
```

每个新案例都先用合成 Excel 文件复现；如果摩擦点真实、规模小，
且上游没有重复，就由与制作者不同的验证者准备补丁。

## 2026-12-11 测试了什么（合成数据，无私人数据）

| 测试 | 结果 |
|---|---|
| 只有一个单元格的工作表 `SoloA1` | 尺寸 `A1:A1` ✅ |
| 4×6 的工作表 `Datos`，带公式 `=B*C` | 尺寸 `A1:F4` ✅ |
| 数字格式 `#,##0.00`（在 es-CO 中读作 1.250,50） | 已保存 ✅ |
| 比索格式 `[$-es-CO]#,##0` | 已保存 ✅ |
| 日期 `dd/mm/yyyy`、百分比 `0.00%` | 已保存 ✅ |
| LibreOffice 重新保存 + 逐单元格比较 | 25 个单元格，**0 处差异** ✅ |

证据：[`evidencia/uso-real-sintetico-2026-12-11.json`](evidencia/uso-real-sintetico-2026-12-11.json)
· 脚本：[`scripts/uso_real_sintetico.py`](scripts/uso_real_sintetico.py)

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
```

## 状态 2026-12-13（M-126）

- 分支已同步到上游 **2.5.4**。摩擦点 **F1 已在上游解决**，
  见 #319（`fix(csv): apply the text section when exporting
  formatted text`，2.5.3）：不再为 F1 提出 PR。2.5.4 还加入了
  FLOOR/CEILING 计算修复（#321）和 MROUND，对农场公式有用，
  且不改变本配套项目的约定。
- 本配套项目现在有自己的 CI，每次变更都会运行文本区预期
  和合成 es-CO 使用测试。

## 状态 2026-12-12

- 外部 PR **#318 已合并**，由维护者合并（货币格式中的语言标签）。
  今天检查时，上游没有未关闭的 issue 或 PR。
- 摩擦点 **F1** 已记录，尚无 PR：`export_csv formatted=true` 忽略
  `@` 文本区（`Café pergamino` 配上 `@" kg"` 会丢失「 kg」）。
  经过测试的预期在 `scripts/check_text_section.py` 中。没有在合并后的
  `main` 上重新复现、没有不同的验证者、没有在同一天通过重复/许可证/CONTRIBUTING
  关口，就不开新 PR。
- 完整细节以及 F2/F3 见 [`FRICCIONES.md`](FRICCIONES.md)。

## 结构

- [`FRICCIONES.md`](FRICCIONES.md) — 可复现摩擦点日志（F1/F2/F3 和已合并的 PR #318）。
- [`scripts/check_text_section.py`](scripts/check_text_section.py) — `@` 文本区的合成预期（F1）。
- [`PLAN-14-DIAS.md`](PLAN-14-DIAS.md) — 14 天真实使用计划。
- [`LICENSE`](LICENSE) — MIT。

<!-- donaciones-lucas-mateo -->
## 支持这个项目

本项目在其许可证下免费且开源，并将一直如此。如果你觉得它有用，并想支持 Lucas Mateo Tabares Franco 的工作，可以自愿捐赠。捐赠不是使用它的必要条件，不会购买功能或支持，也不会改变许可证。

- **Binance Pay ID（Binance UID）:** `73300140`

<details>
<summary>加密货币捐赠</summary>

- **USDT（BEP20 / BNB Smart Chain 网络）:** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC（Bitcoin 网络）:** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX（Tron / TRC20 网络；最低存款 >0.99 TRX）:** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

请仅使用每个资产所示的网络；通过其他网络发送可能导致资金损失。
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

## 许可证与致谢

MIT。作者：**Lucas Mateo Tabares Franco**。来源致谢：
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
（MIT，© 2025-2026 Haris Musa），即本配套项目所陪伴的项目；
本仓库不复制其代码，只是使用并验证它。

---

*结尾（2026-12-13 审查）：活跃并由本项目维护。使用方法：遵循「文件」；每个案例在提出上游补丁之前都先用合成 Excel 复现。本 README 中没有密钥、令牌或私人数据；秘密存放在仓库之外的安全保管库中。作者：Lucas Mateo Tabares Franco。*
