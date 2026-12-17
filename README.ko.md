<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# excel-mcp-server-companion

**Lucas Mateo Tabares Franco**의 자체 동반 프로젝트(MIT)로,
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
(MIT, © 2025-2026 Haris Musa)를 실제로 사용하기 위한 것입니다. 합성 Excel로 먼저, 이후에는 비공개가 아닌
실제 작업으로 사용합니다. 작업 포크: [iglm/excel-mcp-server](https://github.com/iglm/excel-mcp-server).

> 집의 규칙: **실제 사용이 없으면 PR도 없다**. 외부 PR은 작고 재현 가능하며 테스트된
> 마찰이 나타나고 다른 검증자가 검토할 때만 엽니다.
> 개인 데이터(예: SICA)도, 자격 증명도 저장소에 넣지 않습니다.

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

## 하는 일

- 업스트림 패치를 제안하기 전에 합성 Excel(es-CO 형식)로
  `excel-mcp-server`의 실제 마찰을 재현합니다.
- 각 마찰의 테스트된 기대값을 스크립트와 JSON 증거로 저장하여
  개인 데이터 없이 수정 사항을 검증할 수 있게 합니다.
- 마찰 기록과 14일 실제 사용 계획을 유지합니다.

## 사용법

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
python3 scripts/check_text_section.py
```

새 사례는 먼저 합성 Excel로 재현합니다. 마찰이 실제이고 작으며
업스트림에 중복되지 않았다면, 제작자와 다른 검증자와 함께
패치를 준비합니다.

## 2026-12-11에 테스트한 것 (합성, 개인 데이터 없음)

| 테스트 | 결과 |
|---|---|
| 셀 하나뿐인 시트 `SoloA1` | 차원 `A1:A1` ✅ |
| 수식 `=B*C`가 있는 4×6 시트 `Datos` | 차원 `A1:F4` ✅ |
| 숫자 형식 `#,##0.00` (es-CO에서는 1.250,50으로 읽음) | 저장됨 ✅ |
| 페소 형식 `[$-es-CO]#,##0` | 저장됨 ✅ |
| 날짜 `dd/mm/yyyy`, 백분율 `0.00%` | 저장됨 ✅ |
| LibreOffice 재저장 + 셀별 비교 | 25개 셀, **차이 0** ✅ |

증거: [`evidencia/uso-real-sintetico-2026-12-11.json`](evidencia/uso-real-sintetico-2026-12-11.json)
· 스크립트: [`scripts/uso_real_sintetico.py`](scripts/uso_real_sintetico.py)

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
```

## 상태 2026-12-13 (M-126)

- 포크가 업스트림 **2.5.4**에 동기화되었습니다. 마찰 **F1은 업스트림에서 해결**
  되었습니다(#319, `fix(csv): apply the text section when exporting
  formatted text`, 2.5.3). F1에 대한 PR은 더 이상 제안하지 않습니다. 2.5.4에는
  FLOOR/CEILING 계산(#321)과 MROUND 수정도 들어갔으며, 동반 프로젝트의 계약을
  바꾸지 않고 농장 수식에 유용합니다.
- 이 동반 프로젝트에는 이제 자체 CI가 있어 변경마다 텍스트 섹션 기대값과
  합성 es-CO 사용을 실행합니다.

## 상태 2026-12-12

- 외부 PR **#318이 유지관리자에 의해 병합**되었습니다(통화 형식의 언어 태그).
  오늘 확인할 때 업스트림에는 열린 이슈나 PR이 없습니다.
- 마찰 **F1**은 아직 PR 없이 기록되었습니다: `export_csv formatted=true`가
  `@` 텍스트 섹션을 무시합니다(`@" kg"`가 붙은 `Café pergamino`는 « kg»를 잃습니다).
  테스트된 기대값은 `scripts/check_text_section.py`에 있습니다. 병합된
  `main`에 대해 다시 재현하고, 다른 검증자가 있으며, 같은 날 중복/라이선스/CONTRIBUTING
  관문을 통과하지 않으면 새 PR을 열지 않습니다.
- 전체 세부 사항과 F2/F3는 [`FRICCIONES.md`](FRICCIONES.md)에 있습니다.

## 구조

- [`FRICCIONES.md`](FRICCIONES.md) — 재현 가능한 마찰 기록(F1/F2/F3 및 병합된 PR #318).
- [`scripts/check_text_section.py`](scripts/check_text_section.py) — `@` 텍스트 섹션의 합성 기대값(F1).
- [`PLAN-14-DIAS.md`](PLAN-14-DIAS.md) — 14일 실제 사용 계획.
- [`LICENSE`](LICENSE) — MIT.

<!-- donaciones-lucas-mateo -->
## 이 프로젝트 후원하기

이 프로젝트는 라이선스에 따라 무료 오픈 소스이며 앞으로도 그럴 것입니다. 유용하다고 느끼고 Lucas Mateo Tabares Franco의 작업을 후원하고 싶다면 자발적으로 기부할 수 있습니다. 기부는 사용 요건이 아니며, 기능이나 지원을 구매하지 않고, 라이선스를 변경하지 않습니다.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>암호화폐 기부</summary>

- **USDT (BEP20 / BNB Smart Chain 네트워크):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin 네트워크):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 네트워크; 최소 입금 >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

각 자산에 표시된 네트워크만 사용하세요. 다른 네트워크로 보내면 자금을 잃을 수 있습니다.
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

## 라이선스와 출처

MIT. 저자: **Lucas Mateo Tabares Franco**. 출처 표기:
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
(MIT, © 2025-2026 Haris Musa), 이 동반 프로젝트가 함께하는 프로젝트입니다.
이 저장소는 그 코드를 복사하지 않고, 사용하고 검증할 뿐입니다.

---

*마무리(2026-12-13 검토): 활성 상태이며 집에서 유지 관리합니다. 사용법: 파일을 따르세요. 모든 사례는 업스트림 패치를 제안하기 전에 합성 Excel로 재현합니다. 이 README에는 키, 토큰, 개인 데이터가 없습니다. 비밀은 저장소 밖 안전한 보관함에 있습니다. 저자: Lucas Mateo Tabares Franco.*
