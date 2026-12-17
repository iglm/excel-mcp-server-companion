<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# excel-mcp-server-companion

**Lucas Mateo Tabares Franco** का अपना साथी प्रोजेक्ट (MIT), जिससे
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
(MIT, © 2025-2026 Haris Musa) का सच में उपयोग किया जाए: पहले सिंथेटिक Excel फ़ाइलों से और बाद में असली
गैर-निजी काम से। कार्य फ़ोर्क: [iglm/excel-mcp-server](https://github.com/iglm/excel-mcp-server)।

> घर का नियम: **असली उपयोग नहीं तो PR नहीं**। बाहरी PR तभी खुलता है जब कोई छोटा,
> दोहराया जा सकने वाला और परखा हुआ घर्षण सामने आए, जिसकी समीक्षा कोई दूसरा सत्यापनकर्ता करे।
> कोई निजी डेटा नहीं (जैसे SICA), रिपॉज़िटरी में कोई क्रेडेंशियल नहीं।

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

## यह क्या करता है

- अपस्ट्रीम पैच प्रस्तावित करने से पहले सिंथेटिक Excel फ़ाइलों (es-CO प्रारूप) से
  `excel-mcp-server` के असली घर्षण दोहराता है।
- हर घर्षण की परखी हुई अपेक्षा को स्क्रिप्ट और JSON साक्ष्य के रूप में रखता है,
  ताकि सुधार बिना निजी डेटा के सत्यापित किया जा सके।
- घर्षणों का लॉग और 14 दिनों के असली उपयोग की योजना बनाए रखता है।

## उपयोग

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
python3 scripts/check_text_section.py
```

हर नया मामला पहले सिंथेटिक Excel फ़ाइल से दोहराया जाता है; यदि
घर्षण असली, छोटा और अपस्ट्रीम में दोहराया न गया हो, तो पैच
निर्माता से अलग सत्यापनकर्ता के साथ तैयार किया जाता है।

## 2026-12-11 को क्या परखा गया (सिंथेटिक, निजी डेटा के बिना)

| परीक्षण | परिणाम |
|---|---|
| एक ही सेल वाली शीट `SoloA1` | आकार `A1:A1` ✅ |
| सूत्र `=B*C` वाली 4×6 शीट `Datos` | आकार `A1:F4` ✅ |
| संख्या प्रारूप `#,##0.00` (es-CO में 1.250,50 पढ़ा जाता है) | सहेजा गया ✅ |
| पेसो प्रारूप `[$-es-CO]#,##0` | सहेजा गया ✅ |
| तारीख `dd/mm/yyyy`, प्रतिशत `0.00%` | सहेजे गए ✅ |
| LibreOffice में फिर सहेजना + सेल-दर-सेल तुलना | 25 सेल, **0 अंतर** ✅ |

साक्ष्य: [`evidencia/uso-real-sintetico-2026-12-11.json`](evidencia/uso-real-sintetico-2026-12-11.json)
· स्क्रिप्ट: [`scripts/uso_real_sintetico.py`](scripts/uso_real_sintetico.py)

```bash
python3 scripts/uso_real_sintetico.py /tmp/sintetico-es-co.xlsx
```

## स्थिति 2026-12-13 (M-126)

- फ़ोर्क अपस्ट्रीम **2.5.4** से सिंक है। घर्षण **F1 अपस्ट्रीम में सुलझ गया**
  #319 में (`fix(csv): apply the text section when exporting
  formatted text`, 2.5.3): अब F1 के लिए PR प्रस्तावित नहीं होता। 2.5.4 में
  FLOOR/CEILING गणना (#321) और MROUND के सुधार भी आए, जो साथी प्रोजेक्ट का अनुबंध
  बदले बिना खेत के सूत्रों के लिए उपयोगी हैं।
- इस साथी प्रोजेक्ट की अब अपनी CI है, जो हर बदलाव पर टेक्स्ट सेक्शन की अपेक्षा
  और सिंथेटिक es-CO उपयोग चलाती है।

## स्थिति 2026-12-12

- बाहरी PR **#318 मर्ज हुआ** रखरखावकर्ता द्वारा (मुद्रा प्रारूप में भाषा टैग)।
  आज जाँचने पर अपस्ट्रीम में कोई खुला issue या PR नहीं था।
- घर्षण **F1** अभी PR के बिना दर्ज है: `export_csv formatted=true`
  `@` टेक्स्ट सेक्शन को अनदेखा करता है (`@" kg"` के साथ `Café pergamino` अपना « kg» खो देता है)।
  परखी हुई अपेक्षा `scripts/check_text_section.py` में है। मर्ज हुए `main` पर फिर दोहराए बिना,
  अलग सत्यापनकर्ता के बिना और उसी दिन डुप्लिकेट/लाइसेंस/CONTRIBUTING द्वार के बिना
  नया PR नहीं खुलता।
- पूरा विवरण और F2/F3 [`FRICCIONES.md`](FRICCIONES.md) में हैं।

## संरचना

- [`FRICCIONES.md`](FRICCIONES.md) — दोहराए जा सकने वाले घर्षणों का लॉग (F1/F2/F3 और मर्ज हुआ PR #318)।
- [`scripts/check_text_section.py`](scripts/check_text_section.py) — `@` टेक्स्ट सेक्शन की सिंथेटिक अपेक्षा (F1)।
- [`PLAN-14-DIAS.md`](PLAN-14-DIAS.md) — 14 दिनों के असली उपयोग की योजना।
- [`LICENSE`](LICENSE) — MIT।

<!-- donaciones-lucas-mateo -->
## इस परियोजना का समर्थन करें

यह परियोजना अपने लाइसेंस के तहत मुफ़्त और ओपन सोर्स है, और ऐसी ही रहेगी। यदि यह आपको उपयोगी लगे और आप Lucas Mateo Tabares Franco के काम का समर्थन करना चाहें, तो आप स्वैच्छिक दान कर सकते हैं। दान करना इसके उपयोग की शर्त नहीं है, इससे सुविधाएँ या सहायता नहीं मिलती, और लाइसेंस नहीं बदलता।

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>क्रिप्टोकरेंसी दान</summary>

- **USDT (BEP20 / BNB Smart Chain नेटवर्क):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin नेटवर्क):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 नेटवर्क; न्यूनतम जमा >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

प्रत्येक संपत्ति के लिए दिखाए गए नेटवर्क का ही उपयोग करें; किसी अन्य नेटवर्क से भेजने पर धन खो सकता है।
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

## लाइसेंस और श्रेय

MIT। लेखक: **Lucas Mateo Tabares Franco**। स्रोत श्रेय:
[haris-musa/excel-mcp-server](https://github.com/haris-musa/excel-mcp-server)
(MIT, © 2025-2026 Haris Musa), वह प्रोजेक्ट जिसका यह साथी साथ देता है;
यह रिपॉज़िटरी उसका कोड नहीं नकल करती, केवल उसका उपयोग और सत्यापन करती है।

---

*समापन (समीक्षा 2026-12-13): सक्रिय है और घर द्वारा बनाए रखा जाता है। उपयोग: फ़ाइलों का पालन करें; हर मामला अपस्ट्रीम पैच प्रस्तावित करने से पहले सिंथेटिक Excel से दोहराया जाता है। इस README में कोई कुंजी, टोकन या निजी डेटा नहीं है; रहस्य रिपॉज़िटरी के बाहर, सुरक्षित तिजोरी में रहते हैं। लेखक: Lucas Mateo Tabares Franco।*
