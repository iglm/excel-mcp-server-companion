#!/usr/bin/env python3
"""Synthetic probe for friction F1 (2026-12-11, registered 2026-12-12).

Upstream haris-musa/excel-mcp-server 2.5.2 `export_csv formatted=true`
ignored the text section (`@`) of a number format: a cell containing
"Café pergamino" formatted `@" kg"` exported as plain `Café pergamino`,
while Excel/LibreOffice show `Café pergamino kg` and the server's own
TEXT() returns the decorated value.

This companion probe does NOT run upstream code. It encodes the expected
Excel behaviour for the four reproduced variants, so a future upstream
fix (or a regression) can be checked against a written expectation with
synthetic data only. Stdlib only, no network, no private data.
"""
import sys

# (number_format, cell_text, expected_shown) — all synthetic.
CASES = [
    ('@" kg"', "Café pergamino", "Café pergamino kg"),
    ('"Producto: "@', "Café pergamino", "Producto: Café pergamino"),
    ('#,##0;-#,##0;"cero";@" kg"', "Café pergamino", "Café pergamino kg"),
    ('"<< "@" >>"', "Café pergamino", "<< Café pergamino >>"),
    ('@', "00123", "00123"),
    ('General', "00123", "00123"),
]


def text_section(number_format):
    """Return the text (4th, or only) section of a format, or None.

    Sections split on ';' outside quoted literals. A single section with
    '@' is the text section; with four sections the fourth one is.
    """
    sections, buf, in_quotes = [], [], False
    for ch in number_format:
        if ch == '"':
            in_quotes = not in_quotes
            buf.append(ch)
        elif ch == ";" and not in_quotes:
            sections.append("".join(buf))
            buf = []
        else:
            buf.append(ch)
    sections.append("".join(buf))
    if len(sections) >= 4:
        return sections[3]
    if len(sections) == 1 and "@" in sections[0]:
        return sections[0]
    return None


def shown_text(number_format, value):
    """Expected displayed text for a text cell under number_format."""
    section = text_section(number_format)
    if section is None:
        return value
    out, i = [], 0
    while i < len(section):
        ch = section[i]
        if ch == '"':
            j = section.index('"', i + 1)
            out.append(section[i + 1:j])
            i = j + 1
        elif ch == "@":
            out.append(value)
            i += 1
        else:
            out.append(ch)
            i += 1
    return "".join(out)


def escape_formula_text(field):
    """CSV formula-injection escape the export promises (= + - @ prefix)."""
    return "'" + field if field[:1] in ("=", "+", "-", "@") else field


def main():
    failures = 0
    for fmt, value, expected in CASES:
        got = shown_text(fmt, value)
        ok = got == expected
        failures += 0 if ok else 1
        print(f"{'OK ' if ok else 'FAIL'} format={fmt!r} value={value!r} "
              f"shown={got!r} expected={expected!r}")
    # Decorated result still gets the formula escape on export.
    assert escape_formula_text(shown_text('@" kg"', "@SUM(A1)")) == "'@SUM(A1) kg"
    assert escape_formula_text("Café pergamino kg") == "Café pergamino kg"
    print("escape checks OK")
    if failures:
        print(f"{failures} case(s) FAILED")
        return 1
    print(f"all {len(CASES)} text-section cases match Excel expectation")
    return 0


if __name__ == "__main__":
    sys.exit(main())
