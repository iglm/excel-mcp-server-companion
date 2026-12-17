<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# excel-mcp-server-companion

**Lucas Mateo Tabares Franco** の自作コンパニオン（MIT）で、
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
（MIT、© 2025-2026 Haris Musa）を本当に使うためのものです。まず合成 Excel で、次に非公開でない
実際の仕事で使います。作業用フォーク：[iglm/excel-mcp-server](https://github.com/iglm/excel-mcp-server)。

> 家のルール：**実際の使用がなければ PR はなし**。外部 PR は、小さく再現可能で
> テスト済みの摩擦が現れ、別の検証者がレビューした場合にだけ開きます。
> 私的データ（例：SICA）も認証情報もリポジトリに入れません。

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

## 何をするか

- 上流へのパッチを提案する前に、合成 Excel（es-CO 形式）で
  `excel-mcp-server` の実際の摩擦を再現します。
- 各摩擦のテスト済み期待値をスクリプトと JSON 証拠として保存し、
  私的データなしで修正を検証できるようにします。
- 摩擦ログと 14 日間の実使用計画を維持します。

## 使い方

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
python3 scripts/check_text_section.py
```

新しいケースはまず合成 Excel で再現します。摩擦が本物で小さく、
上流で重複していない場合は、制作者とは別の検証者とともに
パッチを準備します。

## 2026-12-11 にテストしたこと（合成、私的データなし）

| テスト | 結果 |
|---|---|
| セルが 1 つだけのシート `SoloA1` | 寸法 `A1:A1` ✅ |
| 式 `=B*C` を持つ 4×6 のシート `Datos` | 寸法 `A1:F4` ✅ |
| 数値形式 `#,##0.00`（es-CO では 1.250,50 と読む） | 保存済み ✅ |
| ペソ形式 `[$-es-CO]#,##0` | 保存済み ✅ |
| 日付 `dd/mm/yyyy`、パーセント `0.00%` | 保存済み ✅ |
| LibreOffice で再保存＋セルごとの比較 | 25 セル、**差異 0** ✅ |

証拠：[`evidencia/uso-real-sintetico-2026-12-11.json`](evidencia/uso-real-sintetico-2026-12-11.json)
・スクリプト：[`scripts/uso_real_sintetico.py`](scripts/uso_real_sintetico.py)

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
```

## 状態 2026-12-13（M-126）

- フォークは上流 **2.5.4** に同期済み。摩擦 **F1 は上流で解決**
  しました（#319、`fix(csv): apply the text section when exporting
  formatted text`、2.5.3）。F1 の PR はもう提案しません。2.5.4 には
  FLOOR/CEILING 計算（#321）と MROUND の修正も入り、コンパニオンの約束を
  変えずに農場の式に役立ちます。
- このコンパニオンには今や独自の CI があり、変更のたびにテキスト区画の
  期待値と合成 es-CO 使用を実行します。

## 状態 2026-12-12

- 外部 PR **#318 がメンテナーによりマージ**されました（通貨形式の言語タグ）。
  今日確認した時点では、上流に開いている issue も PR もありません。
- 摩擦 **F1** は PR なしで記録済み：`export_csv formatted=true` は
  `@` テキスト区画を無視します（`@" kg"` 付きの `Café pergamino` は「 kg」を失います）。
  テスト済み期待値は `scripts/check_text_section.py` にあります。マージ済み
  `main` に対して再現し直し、別の検証者がいて、同日に重複／ライセンス／CONTRIBUTING の
  関門を通らなければ、新しい PR は開きません。
- 完全な詳細と F2/F3 は [`FRICCIONES.md`](FRICCIONES.md) にあります。

## 構成

- [`FRICCIONES.md`](FRICCIONES.md) — 再現可能な摩擦のログ（F1/F2/F3 とマージ済み PR #318）。
- [`scripts/check_text_section.py`](scripts/check_text_section.py) — `@` テキスト区画の合成期待値（F1）。
- [`PLAN-14-DIAS.md`](PLAN-14-DIAS.md) — 14 日間の実使用計画。
- [`LICENSE`](LICENSE) — MIT。

<!-- donaciones-lucas-mateo -->
## このプロジェクトを支援する

このプロジェクトはそのライセンスの下で無料かつオープンソースであり、今後もそうあり続けます。役に立つと感じ、Lucas Mateo Tabares Franco の仕事を支援したい場合は、任意で寄付できます。寄付は使用の要件ではなく、機能やサポートを購入するものでもなく、ライセンスを変更するものでもありません。

- **Binance Pay ID（Binance UID）:** `73300140`

<details>
<summary>暗号資産による寄付</summary>

- **USDT（BEP20 / BNB Smart Chain ネットワーク）:** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC（Bitcoin ネットワーク）:** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX（Tron / TRC20 ネットワーク；最低入金 >0.99 TRX）:** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

各資産に示されたネットワークのみを使用してください。別のネットワークで送ると資金を失う可能性があります。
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

## ライセンスとクレジット

MIT。著者：**Lucas Mateo Tabares Franco**。出典クレジット：
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
（MIT、© 2025-2026 Haris Musa）。このコンパニオンが付き添うプロジェクトです。
このリポジトリはそのコードをコピーせず、使うことと検証することだけをします。

---

*締め（2026-12-13 レビュー）：アクティブで、家が保守しています。使い方：「ファイル」に従うこと。各ケースは上流パッチを提案する前に合成 Excel で再現します。この README にキー、トークン、私的データはありません。秘密はリポジトリの外、安全な保管庫にあります。著者：Lucas Mateo Tabares Franco。*
