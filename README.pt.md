<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# excel-mcp-server-companion

Companion próprio (MIT) de **Lucas Mateo Tabares Franco** para usar de verdade
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
(MIT, © 2025-2026 Haris Musa) com Excel sintético e, depois, com trabalho real
não privado. Fork de trabalho: [iglm/excel-mcp-server](https://github.com/iglm/excel-mcp-server).

> Regra da casa: **sem uso real não há PR**. Só se abre PR externo se aparecer
> uma fricção pequena, reproduzível e testada, revisada por um verificador diferente.
> Nada de dados privados (p. ex. SICA), nada de credenciais no repositório.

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

## O que faz

- Reproduz com Excel sintético (formato es-CO) as fricções reais do
  `excel-mcp-server` antes de propor qualquer patch upstream.
- Guarda a expectativa testada de cada fricção como script e evidência
  JSON, para que o conserto possa ser verificado sem dados privados.
- Mantém o diário de fricções e o plano de uso real de 14 dias.

## Uso

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
python3 scripts/check_text_section.py
```

Todo caso novo é reproduzido primeiro com um Excel sintético; se a
fricção for real, pequena e não estiver duplicada upstream, prepara-se
o patch com verificador diferente do produtor.

## O que foi testado em 2026-12-11 (sintético, sem dados privados)

| Teste | Resultado |
|---|---|
| Planilha `SoloA1` com uma única célula | dimensão `A1:A1` ✅ |
| Planilha `Datos` 4×6 com fórmula `=B*C` | dimensão `A1:F4` ✅ |
| Formato de número `#,##0.00` (lê-se 1.250,50 em es-CO) | guardado ✅ |
| Formato pesos `[$-es-CO]#,##0` | guardado ✅ |
| Data `dd/mm/yyyy`, porcentagem `0.00%` | guardados ✅ |
| Re-salvamento no LibreOffice + comparação célula a célula | 25 células, **0 diferenças** ✅ |

Evidência: [`evidencia/uso-real-sintetico-2026-12-11.json`](evidencia/uso-real-sintetico-2026-12-11.json)
· Script: [`scripts/uso_real_sintetico.py`](scripts/uso_real_sintetico.py)

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
```

## Estado 2026-12-13 (M-126)

- Fork sincronizado com o upstream **2.5.4**. A fricção **F1 foi resolvida
  upstream** em #319 (`fix(csv): apply the text section when exporting
  formatted text`, 2.5.3): já não se propõe PR por F1. Também entraram
  correções de cálculo FLOOR/CEILING (#321) e MROUND em 2.5.4, úteis para
  fórmulas de fazenda sem mudar o contrato do companion.
- Este companion agora tem CI próprio que roda a expectativa da
  seção de texto e o uso sintético es-CO em cada mudança.

## Estado 2026-12-12

- PR externo **#318 mesclado** pelo mantenedor (etiqueta de idioma em
  formato de moeda). Upstream sem issues nem PRs abertos ao revisar hoje.
- Fricção **F1** registrada ainda sem PR: `export_csv formatted=true` ignora
  a seção de texto `@` (`Café pergamino` com `@" kg"` perde o « kg»).
  Expectativa testada em `scripts/check_text_section.py`. Não se abre PR
  novo sem re-reproduzir contra o `main` mesclado, verificador diferente
  e porta de duplicados/licença/CONTRIBUTING no mesmo dia.
- Detalhe completo e F2/F3 em [`FRICCIONES.md`](FRICCIONES.md).

## Estrutura

- [`FRICCIONES.md`](FRICCIONES.md) — diário de fricções reproduzíveis (F1/F2/F3 e PR #318 mesclado).
- [`scripts/check_text_section.py`](scripts/check_text_section.py) — expectativa sintética da seção de texto `@` (F1).
- [`PLAN-14-DIAS.md`](PLAN-14-DIAS.md) — plano de uso real de 14 dias.
- [`LICENSE`](LICENSE) — MIT.

<!-- donaciones-lucas-mateo -->
## Apoie este projeto

Este projeto é gratuito e de código aberto sob a sua licença, e continuará sendo. Se ele for útil para você e quiser apoiar o trabalho de Lucas Mateo Tabares Franco, pode fazer uma doação voluntária. Doar não é requisito para usá-lo, não compra recursos nem suporte, e não muda a licença.

- **Binance Pay ID (UID da Binance):** `73300140`

<details>
<summary>Doação com criptomoedas</summary>

- **USDT (rede BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (rede Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (rede Tron / TRC20; depósito mínimo >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use apenas a rede indicada para cada ativo; enviar por outra rede pode causar a perda dos fundos.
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

## Licença e crédito

MIT. Autor: **Lucas Mateo Tabares Franco**. Crédito de origem:
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
(MIT, © 2025-2026 Haris Musa), o projeto que este companion acompanha;
este repositório não copia seu código, só o usa e o verifica.

---

*Fechamento (revisão 2026-12-13): ativo e em manutenção pela casa. Uso: seguir Arquivos; todo caso é reproduzido com Excel sintético antes de propor um patch upstream. Sem chaves, tokens nem dados privados neste README; os segredos vivem fora do repositório, no cofre seguro. Autor: Lucas Mateo Tabares Franco.*
