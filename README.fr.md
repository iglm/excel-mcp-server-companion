<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# excel-mcp-server-companion

Companion maison (MIT) de **Lucas Mateo Tabares Franco** pour utiliser vraiment
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
(MIT, © 2025-2026 Haris Musa) avec des fichiers Excel synthétiques puis, ensuite, avec du travail réel
non privé. Fork de travail : [iglm/excel-mcp-server](https://github.com/iglm/excel-mcp-server).

> Règle de la maison : **sans usage réel, pas de PR**. On n'ouvre un PR externe que si apparaît
> une friction petite, reproductible et testée, relue par un vérificateur différent.
> Aucune donnée privée (p. ex. SICA), aucun identifiant dans le dépôt.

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

## Ce qu'il fait

- Reproduit avec des fichiers Excel synthétiques (format es-CO) les frictions réelles de
  `excel-mcp-server` avant de proposer le moindre correctif en amont.
- Conserve l'attente testée de chaque friction comme script et preuve
  JSON, pour que la correction puisse être vérifiée sans données privées.
- Tient le journal des frictions et le plan d'usage réel de 14 jours.

## Usage

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
python3 scripts/check_text_section.py
```

Tout nouveau cas est d'abord reproduit avec un fichier Excel synthétique ; si la
friction est réelle, petite et non dupliquée en amont, on prépare
le correctif avec un vérificateur différent du producteur.

## Ce qui a été testé le 2026-12-11 (synthétique, sans données privées)

| Test | Résultat |
|---|---|
| Feuille `SoloA1` avec une seule cellule | dimension `A1:A1` ✅ |
| Feuille `Datos` 4×6 avec formule `=B*C` | dimension `A1:F4` ✅ |
| Format de nombre `#,##0.00` (se lit 1.250,50 en es-CO) | enregistré ✅ |
| Format pesos `[$-es-CO]#,##0` | enregistré ✅ |
| Date `dd/mm/yyyy`, pourcentage `0.00%` | enregistrés ✅ |
| Ré-enregistrement LibreOffice + comparaison cellule par cellule | 25 cellules, **0 différence** ✅ |

Preuve : [`evidencia/uso-real-sintetico-2026-12-11.json`](evidencia/uso-real-sintetico-2026-12-11.json)
· Script : [`scripts/uso_real_sintetico.py`](scripts/uso_real_sintetico.py)

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
```

## État 2026-12-13 (M-126)

- Fork synchronisé sur l'amont **2.5.4**. La friction **F1 a été résolue
  en amont** dans #319 (`fix(csv): apply the text section when exporting
  formatted text`, 2.5.3) : on ne propose plus de PR pour F1. Sont aussi entrées
  des corrections de calcul FLOOR/CEILING (#321) et MROUND en 2.5.4, utiles pour
  les formules de ferme sans changer le contrat du companion.
- Ce companion a maintenant sa propre CI qui exécute l'attente de la
  section de texte et l'usage synthétique es-CO à chaque changement.

## État 2026-12-12

- PR externe **#318 fusionné** par le mainteneur (étiquette de langue en
  format monétaire). Amont sans issues ni PR ouverts lors de la vérification d'aujourd'hui.
- Friction **F1** enregistrée sans PR pour l'instant : `export_csv formatted=true` ignore
  la section de texte `@` (`Café pergamino` avec `@" kg"` perd le « kg »).
  Attente testée dans `scripts/check_text_section.py`. On n'ouvre pas de nouveau PR
  sans re-reproduire contre le `main` fusionné, un vérificateur différent
  et la porte doublons/licence/CONTRIBUTING le même jour.
- Détail complet et F2/F3 dans [`FRICCIONES.md`](FRICCIONES.md).

## Structure

- [`FRICCIONES.md`](FRICCIONES.md) — journal des frictions reproductibles (F1/F2/F3 et PR #318 fusionné).
- [`scripts/check_text_section.py`](scripts/check_text_section.py) — attente synthétique de la section de texte `@` (F1).
- [`PLAN-14-DIAS.md`](PLAN-14-DIAS.md) — plan d'usage réel de 14 jours.
- [`LICENSE`](LICENSE) — MIT.

<!-- donaciones-lucas-mateo -->
## Soutenir ce projet

Ce projet est gratuit et open source sous sa licence, et il le restera. Si vous le trouvez utile et souhaitez soutenir le travail de Lucas Mateo Tabares Franco, vous pouvez faire un don volontaire. Le don n'est pas requis pour l'utiliser, n'achète ni fonctionnalités ni support, et ne change pas la licence.

- **Binance Pay ID (UID Binance):** `73300140`

<details>
<summary>Don en cryptomonnaies</summary>

- **USDT (réseau BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (réseau Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (réseau Tron / TRC20 ; dépôt minimum >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Utilisez uniquement le réseau indiqué pour chaque actif ; un envoi sur un autre réseau peut entraîner la perte des fonds.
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

## Licence et crédit

MIT. Auteur : **Lucas Mateo Tabares Franco**. Crédit d'origine :
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
(MIT, © 2025-2026 Haris Musa), le projet que ce companion accompagne ;
ce dépôt ne copie pas son code, il l'utilise et le vérifie seulement.

---

*Clôture (révision 2026-12-13) : actif et maintenu par la maison. Usage : suivre Fichiers ; chaque cas est reproduit avec un Excel synthétique avant de proposer un correctif en amont. Aucune clé, aucun jeton ni donnée privée dans ce README ; les secrets vivent hors du dépôt, dans le coffre sécurisé. Auteur : Lucas Mateo Tabares Franco.*
