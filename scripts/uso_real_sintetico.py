"""Uso real sintético (sin datos privados): dimensión A1, formatos es-CO y comparación celda a celda.
Genera un .xlsx con openpyxl, lo re-guarda con LibreOffice headless si está disponible
y compara valor por celda entre original y re-guardado. No ejecuta el servidor MCP upstream.
"""
import json, subprocess, sys
from pathlib import Path
from datetime import date
from openpyxl import Workbook, load_workbook

OUT = Path(sys.argv[1]) if len(sys.argv)>1 else Path("sintetico-es-co.xlsx")
wb = Workbook(); ws = wb.active; ws.title = "Datos"
ws.append(["concepto","cantidad","precio_cop","fecha","participacion","total_cop"])
filas=[["cafe pergamino (sintetico)",1250.5,18500,date(2026,12,11),0.125,None],
       ["platano (sintetico)",340.75,1200,date(2026,12,12),0.05,None],
       ["insumo generico (sintetico)",12,45900.5,date(2026,12,13),0.3333,None]]
for r in filas: ws.append(r)
for row in range(2,5):
    ws[f"F{row}"] = f"=B{row}*C{row}"
    ws[f"B{row}"].number_format = '#,##0.00'          # es-CO se lee 1.250,50
    ws[f"C{row}"].number_format = '[$-es-CO]#,##0'    # pesos, locale es-CO
    ws[f"D{row}"].number_format = 'dd/mm/yyyy'        # fecha es-CO
    ws[f"E{row}"].number_format = '0.00%'
    ws[f"F{row}"].number_format = '[$-es-CO]#,##0.00'
solo = wb.create_sheet("SoloA1"); solo["A1"] = "solo A1 (sintetico)"
wb.save(OUT)

wb2 = load_workbook(OUT)
info = {s.title: {"dimension": s.dimensions, "max_row": s.max_row, "max_column": s.max_column} for s in wb2.worksheets}
formatos = {c: wb2["Datos"][c].number_format for c in ["B2","C2","D2","E2","F2"]}
assert info["SoloA1"]["dimension"] == "A1:A1", info
assert info["Datos"]["dimension"] == "A1:F4", info

# Re-guardado LibreOffice + comparación celda a celda (valores; fórmulas como texto)
comparacion = {"libreoffice": "no disponible", "celdas_comparadas": 0, "diferencias": []}
try:
    d = OUT.parent / "libreoffice"; d.mkdir(exist_ok=True)
    subprocess.run(["libreoffice","--headless","--convert-to","xlsx","--outdir",str(d),str(OUT)],
                   check=True, capture_output=True, text=True, timeout=120)
    wb3 = load_workbook(d / OUT.name)
    comparacion["libreoffice"] = "re-guardado ok"
    for s in wb2.worksheets:
        s3 = wb3[s.title]
        for row in s.iter_rows():
            for cell in row:
                comparacion["celdas_comparadas"] += 1
                v3 = s3[cell.coordinate].value
                # LibreOffice puede materializar la fecha igual; comparar str para fechas
                if str(cell.value) != str(v3):
                    comparacion["diferencias"].append(
                        {"hoja": s.title, "celda": cell.coordinate, "original": str(cell.value), "reguardado": str(v3)})
except Exception as e:
    comparacion["libreoffice"] = f"error: {e}"

print(json.dumps({"archivo": str(OUT), "hojas": info, "formatos_es_CO": formatos,
                  "comparacion_celda_a_celda": comparacion}, ensure_ascii=False, indent=2))
